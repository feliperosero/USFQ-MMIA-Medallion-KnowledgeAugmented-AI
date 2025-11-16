"""
Modelo XLM-RoBERTa enriquecido con features ontológicas.

Este módulo implementa un clasificador que combina las representaciones
de XLM-RoBERTa con features extraídas de la ontología (37 features).

Autor: Felipe Rosero
Proyecto: Análisis de Sentimiento en Reddit sobre IA
Fecha: Noviembre 2025
"""

from typing import Optional, Dict, List
import torch
import torch.nn as nn
from transformers import XLMRobertaModel, XLMRobertaConfig


class XLMRobertaEnrichedClassifier(nn.Module):
    """
    Clasificador de sentimiento que combina XLM-RoBERTa + features ontológicas.
    
    Arquitectura:
    1. XLM-RoBERTa encoder → [CLS] embedding (768 dims)
    2. Concatenar con features ontológicas (37 dims)
    3. Capa de fusión (805 → 512)
    4. Capa de clasificación (512 → num_labels)
    
    Args:
        model_name: Nombre del modelo pre-entrenado (default: "xlm-roberta-base")
        num_labels: Número de clases a predecir (default: 3)
        num_ontology_features: Número de features ontológicas (default: 37)
        class_weights: Pesos para balanceo de clases (opcional)
        dropout: Tasa de dropout (default: 0.1)
        fusion_hidden_dim: Dimensión de capa de fusión (default: 512)
        
    Example:
        >>> model = XLMRobertaEnrichedClassifier(num_labels=3)
        >>> outputs = model(
        ...     input_ids=input_ids,
        ...     attention_mask=attention_mask,
        ...     ontology_features=ont_features,
        ...     labels=labels
        ... )
        >>> loss = outputs['loss']
        >>> logits = outputs['logits']
    """
    
    def __init__(
        self,
        model_name: str = "xlm-roberta-base",
        num_labels: int = 3,
        num_ontology_features: int = 37,
        class_weights: Optional[torch.Tensor] = None,
        dropout: float = 0.1,
        fusion_hidden_dim: int = 512,
    ):
        super().__init__()
        
        # Configuración
        self.num_labels = num_labels
        self.num_ontology_features = num_ontology_features
        self.fusion_hidden_dim = fusion_hidden_dim
        
        # Cargar modelo base XLM-RoBERTa (solo encoder, sin classification head)
        config = XLMRobertaConfig.from_pretrained(
            model_name,
            hidden_dropout_prob=dropout,
            attention_probs_dropout_prob=dropout,
        )
        
        self.roberta = XLMRobertaModel.from_pretrained(
            model_name,
            config=config,
        )
        
        # Dimensión de salida de RoBERTa (típicamente 768 para base)
        self.roberta_hidden_size = self.roberta.config.hidden_size
        
        # Dimensión combinada (RoBERTa + ontología)
        combined_size = self.roberta_hidden_size + num_ontology_features
        
        # Capa de fusión: combina representaciones de RoBERTa + ontología
        self.fusion_layer = nn.Sequential(
            nn.Linear(combined_size, fusion_hidden_dim),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.LayerNorm(fusion_hidden_dim),
        )
        
        # Capa de clasificación
        self.classifier = nn.Sequential(
            nn.Linear(fusion_hidden_dim, fusion_hidden_dim // 2),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(fusion_hidden_dim // 2, num_labels),
        )
        
        # Class weights para loss
        self.class_weights = class_weights
        if self.class_weights is not None:
            self.register_buffer('class_weights_tensor', class_weights)
        
        print(f"✓ XLMRobertaEnrichedClassifier inicializado:")
        print(f"   • RoBERTa hidden size: {self.roberta_hidden_size}")
        print(f"   • Ontology features: {num_ontology_features}")
        print(f"   • Combined size: {combined_size}")
        print(f"   • Fusion hidden dim: {fusion_hidden_dim}")
        print(f"   • Num labels: {num_labels}")
    
    def forward(
        self,
        input_ids: torch.Tensor,
        attention_mask: Optional[torch.Tensor] = None,
        ontology_features: Optional[torch.Tensor] = None,
        labels: Optional[torch.Tensor] = None,
        **kwargs
    ) -> Dict[str, torch.Tensor]:
        """
        Forward pass del modelo enriquecido.
        
        Args:
            input_ids: IDs de tokens [batch_size, seq_length]
            attention_mask: Máscara de atención [batch_size, seq_length]
            ontology_features: Features ontológicas [batch_size, 37]
            labels: Etiquetas verdaderas [batch_size]
            **kwargs: Argumentos adicionales que serán filtrados
            
        Returns:
            Dict con 'loss', 'logits', 'roberta_embeddings', 'fused_embeddings'
        """
        # CRÍTICO: Filtrar kwargs antes de pasarlos a RoBERTa
        # El Trainer puede pasar argumentos extra como 'num_items_in_batch'
        # que RoBERTa no acepta
        roberta_valid_kwargs = {}
        valid_keys = {
            'token_type_ids', 'position_ids', 'head_mask', 'inputs_embeds',
            'output_attentions', 'output_hidden_states', 'return_dict'
        }
        for k in list(kwargs.keys()):
            if k in valid_keys:
                roberta_valid_kwargs[k] = kwargs.pop(k)
        
        # 1. Obtener embeddings de RoBERTa
        outputs = self.roberta(
            input_ids=input_ids,
            attention_mask=attention_mask,
            **roberta_valid_kwargs
        )
        
        # Usar [CLS] token (primer token)
        roberta_embeddings = outputs.last_hidden_state[:, 0, :]  # [batch_size, 768]
        
        # 2. Verificar que se proporcionaron features ontológicas
        if ontology_features is None:
            raise ValueError(
                "ontology_features son requeridas para XLMRobertaEnrichedClassifier. "
                "Proporciona un tensor de shape [batch_size, 37]"
            )
        
        # Validar dimensiones
        if ontology_features.size(1) != self.num_ontology_features:
            raise ValueError(
                f"Expected {self.num_ontology_features} ontology features, "
                f"got {ontology_features.size(1)}"
            )
        
        # 3. Concatenar RoBERTa embeddings + ontology features
        combined = torch.cat([roberta_embeddings, ontology_features], dim=1)
        # Shape: [batch_size, 768 + 37 = 805]
        
        # 4. Capa de fusión
        fused = self.fusion_layer(combined)  # [batch_size, fusion_hidden_dim]
        
        # 5. Clasificación
        logits = self.classifier(fused)  # [batch_size, num_labels]
        
        # 6. Calcular loss si se proporcionaron labels
        loss = None
        if labels is not None:
            if self.class_weights is not None:
                loss_fct = nn.CrossEntropyLoss(weight=self.class_weights_tensor)
            else:
                loss_fct = nn.CrossEntropyLoss()
            
            loss = loss_fct(logits.view(-1, self.num_labels), labels.view(-1))
        
        return {
            'loss': loss,
            'logits': logits,
            'roberta_embeddings': roberta_embeddings,
            'fused_embeddings': fused,
        }
    
    def freeze_roberta(self):
        """Congelar parámetros de RoBERTa (entrenar solo fusion + classifier)."""
        for param in self.roberta.parameters():
            param.requires_grad = False
        print("✓ RoBERTa frozen (only fusion + classifier trainable)")
    
    def unfreeze_roberta(self):
        """Descongelar parámetros de RoBERTa."""
        for param in self.roberta.parameters():
            param.requires_grad = True
        print("✓ RoBERTa unfrozen (all parameters trainable)")
    
    def freeze_embeddings(self):
        """Congelar solo embeddings de RoBERTa."""
        for param in self.roberta.embeddings.parameters():
            param.requires_grad = False
        print("✓ RoBERTa embeddings frozen")
    
    def get_num_parameters(self) -> Dict[str, int]:
        """
        Obtener número de parámetros del modelo.
        
        Returns:
            Dict con breakdown de parámetros por componente
        """
        roberta_params = sum(p.numel() for p in self.roberta.parameters())
        fusion_params = sum(p.numel() for p in self.fusion_layer.parameters())
        classifier_params = sum(p.numel() for p in self.classifier.parameters())
        
        total = roberta_params + fusion_params + classifier_params
        trainable = sum(p.numel() for p in self.parameters() if p.requires_grad)
        
        return {
            'total': total,
            'trainable': trainable,
            'frozen': total - trainable,
            'roberta': roberta_params,
            'fusion_layer': fusion_params,
            'classifier': classifier_params,
        }
    
    def save_pretrained(self, save_directory: str):
        """
        Guardar modelo completo.
        
        Args:
            save_directory: Directorio donde guardar
        """
        import os
        os.makedirs(save_directory, exist_ok=True)
        
        # Guardar RoBERTa
        self.roberta.save_pretrained(os.path.join(save_directory, "roberta"))
        
        # Guardar resto del modelo
        torch.save({
            'fusion_layer': self.fusion_layer.state_dict(),
            'classifier': self.classifier.state_dict(),
            'config': {
                'num_labels': self.num_labels,
                'num_ontology_features': self.num_ontology_features,
                'fusion_hidden_dim': self.fusion_hidden_dim,
            }
        }, os.path.join(save_directory, "enriched_components.pt"))
        
        print(f"✓ Enriched model saved to {save_directory}")
    
    @classmethod
    def from_pretrained(
        cls,
        model_path: str,
        class_weights: Optional[torch.Tensor] = None,
    ) -> 'XLMRobertaEnrichedClassifier':
        """
        Cargar modelo desde directorio.
        
        Args:
            model_path: Path al directorio con el modelo guardado
            class_weights: Class weights (opcional)
            
        Returns:
            Instancia de XLMRobertaEnrichedClassifier
        """
        import os
        
        # Cargar componentes enriquecidos
        checkpoint = torch.load(
            os.path.join(model_path, "enriched_components.pt"),
            map_location='cpu'
        )
        
        config = checkpoint['config']
        
        # Crear instancia
        instance = cls(
            model_name=os.path.join(model_path, "roberta"),
            num_labels=config['num_labels'],
            num_ontology_features=config['num_ontology_features'],
            fusion_hidden_dim=config['fusion_hidden_dim'],
            class_weights=class_weights,
        )
        
        # Cargar pesos
        instance.fusion_layer.load_state_dict(checkpoint['fusion_layer'])
        instance.classifier.load_state_dict(checkpoint['classifier'])
        
        print(f"✓ Enriched model loaded from {model_path}")
        return instance


# Función helper para crear modelo enriquecido
def create_xlmroberta_enriched_classifier(
    num_labels: int = 3,
    num_ontology_features: int = 37,
    class_weights: Optional[Dict[int, float]] = None,
    model_name: str = "xlm-roberta-base",
    dropout: float = 0.1,
    fusion_hidden_dim: int = 512,
    device: str = "cuda",
) -> XLMRobertaEnrichedClassifier:
    """
    Crear clasificador enriquecido con configuración estándar del proyecto.
    
    Args:
        num_labels: Número de clases (default: 3)
        num_ontology_features: Número de features ontológicas (default: 37)
        class_weights: Dict con pesos por clase
        model_name: Nombre del modelo pre-entrenado
        dropout: Tasa de dropout
        fusion_hidden_dim: Dimensión de capa de fusión
        device: Dispositivo ('cuda' o 'cpu')
        
    Returns:
        Modelo XLMRobertaEnrichedClassifier configurado
    """
    # Convertir class weights a tensor
    weights_tensor = None
    if class_weights is not None:
        weights_list = [class_weights[i] for i in sorted(class_weights.keys())]
        weights_tensor = torch.tensor(weights_list, dtype=torch.float32)
    
    # Crear modelo
    model = XLMRobertaEnrichedClassifier(
        model_name=model_name,
        num_labels=num_labels,
        num_ontology_features=num_ontology_features,
        class_weights=weights_tensor,
        dropout=dropout,
        fusion_hidden_dim=fusion_hidden_dim,
    )
    
    # Mover a device
    model = model.to(device)
    
    # Mostrar info
    params = model.get_num_parameters()
    print(f"\n🧠 XLM-RoBERTa Enriched Classifier creado:")
    print(f"   • Parámetros totales: {params['total']:,}")
    print(f"   • Parámetros entrenables: {params['trainable']:,}")
    print(f"   • RoBERTa: {params['roberta']:,}")
    print(f"   • Fusion layer: {params['fusion_layer']:,}")
    print(f"   • Classifier: {params['classifier']:,}")
    print(f"   • Device: {device}")
    if class_weights is not None:
        print(f"   • Class weights: {class_weights}")
    
    return model
