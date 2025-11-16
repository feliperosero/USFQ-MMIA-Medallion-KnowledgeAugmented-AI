"""
Modelo base XLM-RoBERTa para clasificación de sentimiento.

Este módulo implementa un wrapper sobre XLMRobertaForSequenceClassification
que facilita su uso en el proyecto, manteniendo compatibilidad con Hugging Face Trainer.

Autor: Felipe Rosero
Proyecto: Análisis de Sentimiento en Reddit sobre IA
Fecha: Noviembre 2025
"""

from typing import Optional, Dict, Any
import torch
import torch.nn as nn
from transformers import XLMRobertaForSequenceClassification, XLMRobertaConfig


class XLMRobertaClassifier(nn.Module):
    """
    Clasificador de sentimiento basado en XLM-RoBERTa.
    
    Esta clase envuelve XLMRobertaForSequenceClassification y añade
    funcionalidades específicas del proyecto como class weights y
    logging de métricas.
    
    Args:
        model_name: Nombre del modelo pre-entrenado (default: "xlm-roberta-base")
        num_labels: Número de clases a predecir (default: 3)
        class_weights: Pesos para balanceo de clases (opcional)
        dropout: Tasa de dropout (default: 0.1)
        
    Example:
        >>> model = XLMRobertaClassifier(num_labels=3)
        >>> outputs = model(input_ids, attention_mask=attention_mask, labels=labels)
        >>> loss = outputs.loss
        >>> logits = outputs.logits
    """
    
    def __init__(
        self,
        model_name: str = "xlm-roberta-base",
        num_labels: int = 3,
        class_weights: Optional[torch.Tensor] = None,
        dropout: float = 0.1,
    ):
        super().__init__()
        
        # Configuración del modelo
        config = XLMRobertaConfig.from_pretrained(
            model_name,
            num_labels=num_labels,
            hidden_dropout_prob=dropout,
            attention_probs_dropout_prob=dropout,
        )
        
        # Cargar modelo pre-entrenado
        self.model = XLMRobertaForSequenceClassification.from_pretrained(
            model_name,
            config=config,
        )
        
        # Guardar configuración
        self.num_labels = num_labels
        self.class_weights = class_weights
        
        # Si hay class weights, moverlos al mismo dispositivo que el modelo
        if self.class_weights is not None:
            self.register_buffer('class_weights_tensor', class_weights)
    
    def forward(
        self,
        input_ids: torch.Tensor,
        attention_mask: Optional[torch.Tensor] = None,
        token_type_ids: Optional[torch.Tensor] = None,
        labels: Optional[torch.Tensor] = None,
        **kwargs
    ) -> Dict[str, torch.Tensor]:
        """
        Forward pass del modelo.
        
        Args:
            input_ids: IDs de tokens de entrada [batch_size, seq_length]
            attention_mask: Máscara de atención [batch_size, seq_length]
            token_type_ids: IDs de tipo de token (no usado en RoBERTa)
            labels: Etiquetas verdaderas para cálculo de loss [batch_size]
            **kwargs: Argumentos adicionales (se filtran los no soportados)
            
        Returns:
            Dict con 'loss' (si labels provided) y 'logits'
        """
        # Filtrar kwargs no soportados por el modelo base
        # Transformers 4.57+ pasa num_items_in_batch que no es soportado por el modelo base
        supported_kwargs = {}
        unsupported_keys = {'num_items_in_batch', 'return_dict'}
        for key, value in kwargs.items():
            if key not in unsupported_keys:
                supported_kwargs[key] = value
        
        # Forward pass del modelo base
        outputs = self.model(
            input_ids=input_ids,
            attention_mask=attention_mask,
            token_type_ids=token_type_ids,
            labels=None,  # Calcularemos el loss manualmente si hay class weights
            **supported_kwargs
        )
        
        logits = outputs.logits
        
        # Calcular loss si se proporcionaron labels
        loss = None
        if labels is not None:
            if self.class_weights is not None:
                # Loss con class weights
                loss_fct = nn.CrossEntropyLoss(weight=self.class_weights_tensor)
            else:
                # Loss estándar
                loss_fct = nn.CrossEntropyLoss()
            
            loss = loss_fct(logits.view(-1, self.num_labels), labels.view(-1))
        
        return {
            'loss': loss,
            'logits': logits,
        }
    
    def freeze_base_model(self):
        """Congelar parámetros del modelo base (útil para fine-tuning incremental)."""
        for param in self.model.roberta.parameters():
            param.requires_grad = False
        print("✓ Base model frozen (only classifier head trainable)")
    
    def unfreeze_base_model(self):
        """Descongelar parámetros del modelo base."""
        for param in self.model.roberta.parameters():
            param.requires_grad = True
        print("✓ Base model unfrozen (all parameters trainable)")
    
    # Aliases para compatibilidad
    def freeze_base(self):
        """Alias para freeze_base_model()."""
        self.freeze_base_model()
    
    def unfreeze_base(self):
        """Alias para unfreeze_base_model()."""
        self.unfreeze_base_model()
    
    def freeze_embeddings(self):
        """Congelar solo la capa de embeddings."""
        for param in self.model.roberta.embeddings.parameters():
            param.requires_grad = False
        print("✓ Embeddings frozen")
    
    def get_num_parameters(self) -> Dict[str, int]:
        """
        Obtener número de parámetros del modelo.
        
        Returns:
            Dict con total, trainable y frozen parameters
        """
        total = sum(p.numel() for p in self.parameters())
        trainable = sum(p.numel() for p in self.parameters() if p.requires_grad)
        frozen = total - trainable
        
        return {
            'total': total,
            'trainable': trainable,
            'frozen': frozen,
        }
    
    def save_pretrained(self, save_directory: str):
        """
        Guardar modelo en formato Hugging Face.
        
        Args:
            save_directory: Directorio donde guardar el modelo
        """
        self.model.save_pretrained(save_directory)
        print(f"✓ Model saved to {save_directory}")
    
    @classmethod
    def from_pretrained(cls, model_path: str, **kwargs) -> 'XLMRobertaClassifier':
        """
        Cargar modelo desde directorio.
        
        Args:
            model_path: Path al directorio con el modelo guardado
            **kwargs: Argumentos adicionales para el constructor
            
        Returns:
            Instancia de XLMRobertaClassifier
        """
        # Cargar configuración
        config = XLMRobertaConfig.from_pretrained(model_path)
        
        # Crear instancia
        instance = cls(
            model_name=model_path,
            num_labels=config.num_labels,
            **kwargs
        )
        
        print(f"✓ Model loaded from {model_path}")
        return instance


class XLMRobertaClassifierWithMetrics(XLMRobertaClassifier):
    """
    Extensión de XLMRobertaClassifier que trackea métricas durante entrenamiento.
    
    Útil para logging detallado y análisis de convergencia.
    """
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.training_metrics = {
            'losses': [],
            'accuracies': [],
            'learning_rates': [],
        }
    
    def forward(self, *args, **kwargs):
        """Forward pass con tracking de métricas."""
        outputs = super().forward(*args, **kwargs)
        
        # Trackear loss durante entrenamiento
        if self.training and outputs['loss'] is not None:
            self.training_metrics['losses'].append(outputs['loss'].item())
        
        return outputs
    
    def get_metrics(self) -> Dict[str, Any]:
        """Obtener métricas acumuladas."""
        return self.training_metrics.copy()
    
    def reset_metrics(self):
        """Resetear métricas acumuladas."""
        self.training_metrics = {
            'losses': [],
            'accuracies': [],
            'learning_rates': [],
        }


# Función helper para crear modelo con configuración estándar
def create_xlmroberta_classifier(
    num_labels: int = 3,
    class_weights: Optional[Dict[int, float]] = None,
    model_name: str = "xlm-roberta-base",
    dropout: float = 0.1,
    device: str = "cuda",
) -> XLMRobertaClassifier:
    """
    Crear clasificador XLM-RoBERTa con configuración estándar del proyecto.
    
    Args:
        num_labels: Número de clases (default: 3 para neg/neu/pos)
        class_weights: Dict con pesos por clase {0: w0, 1: w1, 2: w2}
        model_name: Nombre del modelo pre-entrenado
        dropout: Tasa de dropout
        device: Dispositivo ('cuda' o 'cpu')
        
    Returns:
        Modelo XLMRobertaClassifier configurado y movido al device
    """
    # Convertir class weights a tensor si se proporcionaron
    weights_tensor = None
    if class_weights is not None:
        weights_list = [class_weights[i] for i in sorted(class_weights.keys())]
        weights_tensor = torch.tensor(weights_list, dtype=torch.float32)
    
    # Crear modelo
    model = XLMRobertaClassifier(
        model_name=model_name,
        num_labels=num_labels,
        class_weights=weights_tensor,
        dropout=dropout,
    )
    
    # Mover a device
    model = model.to(device)
    
    # Mostrar info del modelo
    params = model.get_num_parameters()
    print(f"\n🤖 XLM-RoBERTa Classifier creado:")
    print(f"   • Nombre: {model_name}")
    print(f"   • Num labels: {num_labels}")
    print(f"   • Parámetros totales: {params['total']:,}")
    print(f"   • Parámetros entrenables: {params['trainable']:,}")
    print(f"   • Dropout: {dropout}")
    print(f"   • Device: {device}")
    if class_weights is not None:
        print(f"   • Class weights: {class_weights}")
    
    return model
