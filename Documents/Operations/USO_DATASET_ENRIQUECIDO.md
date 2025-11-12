# Guía de Uso - Dataset Gold Enriquecido con Ontología

**Versión:** v04.1  
**Fecha:** 2025-11-12  
**Dataset:** `data/gold/gold_enriched_ontology.parquet`  
**Autor:** Felipe Rosero

---

## 📋 Tabla de Contenidos

1. [Introducción](#introducción)
2. [Estructura del Dataset](#estructura-del-dataset)
3. [Features Ontológicas](#features-ontológicas)
4. [Consideraciones para Modelado](#consideraciones-para-modelado)
5. [Ejemplos de Uso](#ejemplos-de-uso)
6. [Mejores Prácticas](#mejores-prácticas)
7. [Referencias Bibliográficas](#referencias-bibliográficas)

---

## 🎯 Introducción

El dataset Gold enriquecido integra **81 features ontológicas** generadas automáticamente a partir de:
- **Ontología de dominio**: Conceptos específicos de Inteligencia Artificial y tecnología
- **Análisis de sentimiento contextual**: Polaridad de palabras considerando su contexto (ventana ±5 palabras)
- **Detección de emociones**: Identificación de estados emocionales en el texto
- **Modificadores lingüísticos**: Intensificadores, negaciones y atenuadores

### Ventajas del Dataset Enriquecido

- ✅ **+10.82% mejora en F1-macro** vs baseline TF-IDF (0.6265 vs 0.5653)
- ✅ **Independiente de embeddings**: No requiere modelos de lenguaje pre-entrenados
- ✅ **Interpretable**: Cada feature tiene significado semántico claro
- ✅ **Bajo costo computacional**: Features numéricas precalculadas
- ✅ **Compatible con cualquier modelo**: ML tradicional, DL, LLMs

---

## 📊 Estructura del Dataset

### Columnas Principales

#### Identificación y Metadatos
```python
- id: str                    # Identificador único del post (formato: {subreddit}_{post_id})
- subreddit: str             # Nombre del subreddit de origen
- fecha_creacion: datetime   # Timestamp de publicación
- autor: str                 # Username del autor (anonimizado si necesario)
```

#### Contenido Textual
```python
- titulo: str                # Título del post
- texto: str                 # Cuerpo del post (texto principal)
- texto_limpio: str          # Texto preprocesado (lowercase, sin puntuación)
```

⚠️ **IMPORTANTE**: Para enriquecimiento ontológico se usa `titulo + texto` concatenados, NO solo `texto_limpio`. Los títulos contienen keywords críticas ("AI", "ML", "machine learning") esenciales para detección de dominio.

#### Labels y Splits
```python
- label: int                 # Etiqueta de sentimiento: 0=Negativo, 1=Neutro, 2=Positivo
- split: str                 # División del dataset: 'train', 'val', 'test'
```

**Distribución de Labels:**
- Negativo (0): 242 posts (15.0%)
- Neutro (1): 561 posts (34.8%)
- Positivo (2): 811 posts (50.2%)

**Distribución de Splits:**
- Train: 968 posts (60%)
- Val: 323 posts (20%)
- Test: 323 posts (20%)

#### Features Baseline (90 columnas)
```python
- num_palabras: int          # Conteo de palabras en el texto
- num_caracteres: int        # Longitud del texto
- num_frases: int            # Número de oraciones
- num_palabras_unicas: int   # Vocabulario único
- es_pregunta: bool          # Detecta interrogaciones
- tiene_link: bool           # Contiene URLs
- autor_flair_texto: str     # Flair del autor en el subreddit
- ... (total 90 features)
```

#### Features Ontológicas (81 columnas)

Todas las features ontológicas siguen el prefijo `ont_*`. Ver sección detallada a continuación.

### Dimensiones del Dataset

```python
- Total de posts: 1,614
- Total de columnas: 171 (90 baseline + 81 ontológicas)
- Tamaño archivo: 3.25 MB (Parquet comprimido)
- Posts con detección ontológica: 1,614 (100%)
```

---

## 🧬 Features Ontológicas

### Taxonomía de Features

Las 81 features ontológicas se organizan en 4 categorías principales:

#### 1. Dominio (`ont_domain_*`) - 27 features

Conceptos específicos del dominio de IA/Tecnología extraídos de la ontología RDF.

**Dominios principales:**
- `ont_domain_1_InteligenciaArtificial`: Términos generales de IA (ai, artificial intelligence, machine intelligence)
- `ont_domain_2_AprendizajeAutomatico`: ML específico (machine learning, deep learning, neural networks)
- `ont_domain_3_Tecnologia`: Tecnología general (technology, tech, software, hardware)
- `ont_domain_4_Futuro`: Conceptos futuristas (future, singularity, automation)
- `ont_domain_5_Datos`: Data science (data, dataset, big data, analytics)
- `ont_domain_6_Trabajo`: Empleo y automatización (job, employment, automation, workforce)
- `ont_domain_7_Ciencia`: Investigación científica (science, research, study)
- ... (total 27 dominios)

**Valores:** Conteo de menciones del dominio en el texto (0 si no se detecta).

**Ejemplo:**
```python
post = "GPT-4 is revolutionizing AI and machine learning applications"
ont_domain_1_InteligenciaArtificial = 2  # "GPT-4", "AI"
ont_domain_2_AprendizajeAutomatico = 1   # "machine learning"
```

#### 2. Sentimiento Contextual (`ont_sentiment_*`) - 18 features

Polaridad de palabras considerando su contexto dentro de una ventana de ±5 palabras.

**Features principales:**
- `ont_sentiment_positive_count`: Número de palabras positivas detectadas
- `ont_sentiment_negative_count`: Número de palabras negativas detectadas
- `ont_sentiment_positive_score`: Score acumulado positivo (ponderado por contexto)
- `ont_sentiment_negative_score`: Score acumulado negativo
- `ont_sentiment_net_polarity`: Polaridad neta (positivo - negativo)
- `ont_sentiment_intensity`: Intensidad total del sentimiento

**Contexto de ventana:**
El score de cada palabra se ajusta según palabras cercanas (±5 posiciones):
- Intensificadores (very, extremely): Multiplican el score por 1.5x
- Negaciones (not, never): Invierten la polaridad (-1.0x)
- Atenuadores (somewhat, slightly): Reducen el score a 0.7x

**Ejemplo:**
```python
# Texto: "This AI tool is extremely useful but not perfect"
ont_sentiment_positive_count = 2      # "useful", "perfect"
ont_sentiment_positive_score = 2.5    # "extremely useful" (1.0 * 1.5) + "perfect" (1.0)
ont_sentiment_negative_count = 0
ont_sentiment_net_polarity = 2.5      # Solo positivos
```

#### 3. Emociones (`ont_emotion_*`) - 20 features

Detección de estados emocionales basados en léxico afectivo.

**Categorías de emociones:**
- `ont_emotion_joy_*`: Alegría, felicidad, entusiasmo
- `ont_emotion_fear_*`: Miedo, ansiedad, preocupación
- `ont_emotion_surprise_*`: Sorpresa, asombro
- `ont_emotion_anger_*`: Enojo, frustración

**Sub-features por emoción:**
- `_count`: Número de palabras de esa emoción
- `_score`: Score acumulado
- `_avg_intensity`: Intensidad promedio
- `_max_intensity`: Intensidad máxima detectada
- `_dominant`: Flag booleano (1 si es la emoción dominante, 0 si no)

**Pesos diferenciales (según intensidad en ontología):**
- EXTREMO: 2.0x (e.g., "furious", "ecstatic")
- ALTO: 1.5x (e.g., "angry", "happy")
- MODERADO: 1.0x (e.g., "annoyed", "pleased")

**Ejemplo:**
```python
# Texto: "I'm extremely excited about this breakthrough!"
ont_emotion_joy_count = 2           # "excited", "breakthrough"
ont_emotion_joy_score = 3.0         # "extremely excited" (1.5 * 1.5) + "breakthrough" (1.0)
ont_emotion_joy_avg_intensity = 1.5
ont_emotion_joy_dominant = 1        # Emoción principal
```

#### 4. Modificadores (`ont_modifier_*`) - 16 features

Elementos lingüísticos que modifican la intensidad o polaridad del sentimiento.

**Tipos de modificadores:**
- `ont_modifier_intensifier_*`: Intensificadores (very, extremely, highly, incredibly)
- `ont_modifier_negation_*`: Negaciones (not, never, no, neither)
- `ont_modifier_diminisher_*`: Atenuadores (slightly, somewhat, barely, hardly)

**Sub-features:**
- `_count`: Número de modificadores detectados
- `_near_positive`: Modificadores cerca de palabras positivas
- `_near_negative`: Modificadores cerca de palabras negativas
- `_avg_distance`: Distancia promedio a palabras de sentimiento

**Ejemplo:**
```python
# Texto: "AI is not very dangerous but slightly concerning"
ont_modifier_negation_count = 1           # "not"
ont_modifier_negation_near_positive = 0   
ont_modifier_negation_near_negative = 1   # "not" + "dangerous"
ont_modifier_intensifier_count = 1        # "very"
ont_modifier_diminisher_count = 1         # "slightly"
```

### Resumen de Activación

**Activación promedio general:** 17.95%  
**Activación de dominio IA:** 59.11% de posts (954/1,614)

**Distribución de activación por tipo:**
- Dominio: ~8-12% (alta variabilidad según dominio específico)
- Sentimiento: ~25-30% (más consistente)
- Emociones: ~15-20%
- Modificadores: ~10-15%

---

## ⚙️ Consideraciones para Modelado

### 1. Carga del Dataset

```python
import pandas as pd
from pathlib import Path

# Ruta al dataset
dataset_path = Path("data/gold/gold_enriched_ontology.parquet")
df = pd.read_parquet(dataset_path)

# Verificar estructura
print(f"Shape: {df.shape}")
print(f"Columns: {df.columns.tolist()[:10]}...")  # Primeras 10 columnas
```

### 2. Extracción de Features Ontológicas

```python
# Filtrar solo columnas ontológicas
ont_cols = [col for col in df.columns if col.startswith('ont_')]
print(f"Total features ontológicas: {len(ont_cols)}")

# Por tipo
domain_cols = [c for c in ont_cols if 'domain' in c]
sentiment_cols = [c for c in ont_cols if 'sentiment' in c]
emotion_cols = [c for c in ont_cols if 'emotion' in c]
modifier_cols = [c for c in ont_cols if 'modifier' in c]

print(f"  • Dominio: {len(domain_cols)}")
print(f"  • Sentimiento: {len(sentiment_cols)}")
print(f"  • Emociones: {len(emotion_cols)}")
print(f"  • Modificadores: {len(modifier_cols)}")
```

### 3. Uso de Splits Predefinidos

⚠️ **IMPORTANTE**: El dataset incluye splits predefinidos (`train`, `val`, `test`) balanceados estratificadamente. **Se recomienda usar estos splits** para comparabilidad de resultados.

```python
# Usar splits predefinidos
train_df = df[df['split'] == 'train']
val_df = df[df['split'] == 'val']
test_df = df[df['split'] == 'test']

# Extraer labels
y_train = train_df['label'].values
y_val = val_df['label'].values
y_test = test_df['label'].values

print(f"Train: {len(train_df)} posts")
print(f"Val: {len(val_df)} posts")
print(f"Test: {len(test_df)} posts")
```

Si necesitas nuevos splits (ej. cross-validation):

```python
from sklearn.model_selection import train_test_split

X = df.drop(columns=['label', 'split'])
y = df['label']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, 
    test_size=0.2, 
    random_state=42,
    stratify=y  # Mantener distribución de labels
)
```

### 4. Integración con Machine Learning Tradicional

#### Opción A: Solo Features Ontológicas

```python
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

# Extraer solo features ontológicas
X_train_ont = train_df[ont_cols].values
X_test_ont = test_df[ont_cols].values

# Entrenar modelo
clf = LogisticRegression(class_weight='balanced', max_iter=1000)
clf.fit(X_train_ont, y_train)

# Evaluar
y_pred = clf.predict(X_test_ont)
```

⚠️ **Limitación**: Solo ontología da F1 ~0.45-0.50 (insuficiente para producción).

#### Opción B: TF-IDF + Ontología (RECOMENDADO)

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.sparse import hstack

# 1. Crear texto completo (titulo + texto)
train_df['text_full'] = train_df['titulo'].fillna('') + ' ' + train_df['texto'].fillna('')
test_df['text_full'] = test_df['titulo'].fillna('') + ' ' + test_df['texto'].fillna('')

# 2. Vectorización TF-IDF
vectorizer = TfidfVectorizer(max_features=1000, ngram_range=(1, 2))
X_train_tfidf = vectorizer.fit_transform(train_df['text_full'])
X_test_tfidf = vectorizer.transform(test_df['text_full'])

# 3. Features ontológicas
X_train_ont = train_df[ont_cols].values
X_test_ont = test_df[ont_cols].values

# 4. Combinar (sparse + dense)
X_train_combined = hstack([X_train_tfidf, X_train_ont])
X_test_combined = hstack([X_test_tfidf, X_test_ont])

# 5. Entrenar
clf = LogisticRegression(class_weight='balanced', max_iter=1000)
clf.fit(X_train_combined, y_train)
y_pred = clf.predict(X_test_combined)

# Resultado esperado: F1-macro ~0.62-0.64 (+10% vs solo TF-IDF)
```

### 5. Integración con Deep Learning

#### Opción A: Embeddings + Ontología (Arquitectura Dual)

```python
import torch
import torch.nn as nn
from transformers import AutoTokenizer, AutoModel

class SentimentClassifierWithOntology(nn.Module):
    def __init__(self, bert_model, ont_dim=81, hidden_dim=256, num_classes=3):
        super().__init__()
        self.bert = AutoModel.from_pretrained(bert_model)
        
        # Branch de embeddings
        self.bert_projection = nn.Linear(768, hidden_dim)  # BERT base
        
        # Branch de ontología
        self.ont_projection = nn.Linear(ont_dim, hidden_dim)
        
        # Fusion layer
        self.fusion = nn.Sequential(
            nn.Linear(hidden_dim * 2, hidden_dim),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(hidden_dim, num_classes)
        )
    
    def forward(self, input_ids, attention_mask, ont_features):
        # Embeddings de texto
        bert_out = self.bert(input_ids=input_ids, attention_mask=attention_mask)
        text_emb = self.bert_projection(bert_out.last_hidden_state[:, 0, :])  # [CLS]
        
        # Features ontológicas
        ont_emb = self.ont_projection(ont_features)
        
        # Concatenar y fusionar
        combined = torch.cat([text_emb, ont_emb], dim=1)
        logits = self.fusion(combined)
        
        return logits

# Uso
model = SentimentClassifierWithOntology('bert-base-uncased')
tokenizer = AutoTokenizer.from_pretrained('bert-base-uncased')

# Preparar batch
texts = train_df['text_full'].tolist()
ont_feats = torch.FloatTensor(train_df[ont_cols].values)
labels = torch.LongTensor(train_df['label'].values)

# Tokenizar
encoded = tokenizer(texts, padding=True, truncation=True, return_tensors='pt')

# Forward pass
logits = model(
    input_ids=encoded['input_ids'],
    attention_mask=encoded['attention_mask'],
    ont_features=ont_feats
)
```

#### Opción B: Ontología como Attention Weights

```python
class OntologyGuidedAttention(nn.Module):
    """Usa features ontológicas para modular attention en transformer."""
    
    def __init__(self, ont_dim=81):
        super().__init__()
        self.ont_to_attention = nn.Linear(ont_dim, 1)
    
    def forward(self, hidden_states, ont_features):
        # ont_features: [batch, ont_dim]
        # hidden_states: [batch, seq_len, hidden_dim]
        
        # Generar pesos de atención desde ontología
        ont_weight = torch.sigmoid(self.ont_to_attention(ont_features))  # [batch, 1]
        
        # Modular hidden states
        weighted_hidden = hidden_states * ont_weight.unsqueeze(1)
        
        return weighted_hidden
```

### 6. Normalización y Escalado

**¿Normalizar features ontológicas?**

✅ **SÍ normalizar si:**
- Usas modelos sensibles a escala (SVM, KNN, redes neuronales)
- Combinas con TF-IDF (ya normalizado por documento)
- Tienes features con rangos muy diferentes

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_train_ont_scaled = scaler.fit_transform(train_df[ont_cols])
X_test_ont_scaled = scaler.transform(test_df[ont_cols])
```

❌ **NO normalizar si:**
- Usas tree-based models (Random Forest, XGBoost, LightGBM)
- Necesitas interpretabilidad directa de coeficientes
- Features ya están en escala similar (0-10)

### 7. Manejo de Sparsity

Las features ontológicas son **altamente sparse** (17.95% activación promedio).

**Estrategias:**

1. **Imputación explícita** (ya aplicada en dataset):
   - Valores faltantes → 0.0 (significa "sin detección", no "dato faltante")
   - NO usar `fillna()` adicional

2. **Feature selection**:
```python
from sklearn.feature_selection import SelectKBest, f_classif

# Seleccionar top-K features más discriminativas
selector = SelectKBest(score_func=f_classif, k=30)
X_train_selected = selector.fit_transform(X_train_ont, y_train)
X_test_selected = selector.transform(X_test_ont)

# Ver features seleccionadas
selected_features = [ont_cols[i] for i in selector.get_support(indices=True)]
print(f"Top features: {selected_features[:10]}")
```

3. **Regularización L1** (para modelos lineales):
```python
from sklearn.linear_model import LogisticRegression

clf = LogisticRegression(
    penalty='l1',           # Sparsity-inducing
    solver='liblinear',
    C=0.5,                  # Regularización fuerte
    class_weight='balanced'
)
```

### 8. Class Imbalance

**Distribución desbalanceada:**
- Negativo: 15.0%
- Neutro: 34.8%
- Positivo: 50.2%

**Soluciones:**

1. **Class weights** (RECOMENDADO):
```python
clf = LogisticRegression(class_weight='balanced')
# O manualmente:
class_weights = {0: 3.34, 1: 1.44, 2: 1.0}  # Inversamente proporcional
```

2. **Oversampling** (SMOTE):
```python
from imblearn.over_sampling import SMOTE

smote = SMOTE(random_state=42)
X_train_resampled, y_train_resampled = smote.fit_resample(X_train_combined, y_train)
```

3. **Focal Loss** (para DL):
```python
import torch.nn.functional as F

class FocalLoss(nn.Module):
    def __init__(self, alpha=0.25, gamma=2.0):
        super().__init__()
        self.alpha = alpha
        self.gamma = gamma
    
    def forward(self, inputs, targets):
        ce_loss = F.cross_entropy(inputs, targets, reduction='none')
        pt = torch.exp(-ce_loss)
        focal_loss = self.alpha * (1 - pt) ** self.gamma * ce_loss
        return focal_loss.mean()
```

---

## 💻 Ejemplos de Uso

### Ejemplo 1: Quick Start Básico

Ver script completo: `src/ontology/quick_start_gold_enrichment.py`

```bash
cd /home/froserop/tesis
python src/ontology/quick_start_gold_enrichment.py
```

**Output esperado:**
```
F1-Macro Baseline (TF-IDF):    0.5653
F1-Macro Enriquecido:          0.6265
Mejora:                        +10.82%
```

### Ejemplo 2: Análisis de Importancia de Features

```python
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Entrenar Random Forest
rf = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')
rf.fit(X_train_combined, y_train)

# Extraer importancias
tfidf_importances = rf.feature_importances_[:1000]  # Primeros 1000 (TF-IDF)
ont_importances = rf.feature_importances_[1000:]    # Siguientes 81 (Ontología)

# Top 10 features ontológicas más importantes
ont_importance_df = pd.DataFrame({
    'feature': ont_cols,
    'importance': ont_importances
}).sort_values('importance', ascending=False)

print("Top 10 Features Ontológicas:")
print(ont_importance_df.head(10))

# Contribución relativa
total_tfidf = tfidf_importances.sum()
total_ont = ont_importances.sum()
pct_ont = 100 * total_ont / (total_tfidf + total_ont)

print(f"\nContribución ontología: {pct_ont:.2f}%")
```

### Ejemplo 3: Cross-Validation con Ontología

```python
from sklearn.model_selection import cross_val_score, StratifiedKFold

# Preparar datos combinados
X_combined = hstack([
    vectorizer.fit_transform(df['text_full']),
    df[ont_cols].values
])
y = df['label'].values

# Cross-validation estratificado (5 folds)
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
clf = LogisticRegression(class_weight='balanced', max_iter=1000)

scores = cross_val_score(clf, X_combined, y, cv=cv, scoring='f1_macro')

print(f"F1-Macro CV: {scores.mean():.4f} ± {scores.std():.4f}")
print(f"Folds: {scores}")
```

### Ejemplo 4: Análisis de Activación por Label

```python
# Analizar qué features ontológicas son más activas en cada sentimiento
for label, name in {0: 'Negativo', 1: 'Neutro', 2: 'Positivo'}.items():
    label_df = df[df['label'] == label]
    
    print(f"\n{name} ({len(label_df)} posts):")
    
    # Top 5 features más activas
    activation = (label_df[ont_cols] > 0).sum().sort_values(ascending=False)
    for feat, count in activation.head(5).items():
        pct = 100 * count / len(label_df)
        feat_name = feat.replace('ont_', '').replace('_', ' ')
        print(f"  • {feat_name}: {count} ({pct:.1f}%)")
```

### Ejemplo 5: Fine-tuning BERT con Ontología

```python
from transformers import Trainer, TrainingArguments
from torch.utils.data import Dataset

class OntologyDataset(Dataset):
    def __init__(self, texts, ont_features, labels, tokenizer):
        self.encodings = tokenizer(texts, truncation=True, padding=True)
        self.ont_features = torch.FloatTensor(ont_features)
        self.labels = torch.LongTensor(labels)
    
    def __getitem__(self, idx):
        item = {key: torch.tensor(val[idx]) for key, val in self.encodings.items()}
        item['ont_features'] = self.ont_features[idx]
        item['labels'] = self.labels[idx]
        return item
    
    def __len__(self):
        return len(self.labels)

# Preparar datasets
train_dataset = OntologyDataset(
    train_df['text_full'].tolist(),
    train_df[ont_cols].values,
    train_df['label'].values,
    tokenizer
)

# Training arguments
training_args = TrainingArguments(
    output_dir='./results',
    num_train_epochs=3,
    per_device_train_batch_size=16,
    learning_rate=2e-5,
    weight_decay=0.01,
    evaluation_strategy='epoch',
    save_strategy='epoch',
    load_best_model_at_end=True,
    metric_for_best_model='f1_macro'
)

# Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=val_dataset,
    compute_metrics=compute_metrics
)

trainer.train()
```

---

## 🎯 Mejores Prácticas

### 1. Reproducibilidad

✅ **DO:**
- Usar splits predefinidos del dataset para comparabilidad
- Fijar `random_state` en todos los componentes estocásticos
- Documentar versiones de librerías (`requirements.txt`)
- Guardar configuración de modelos en JSON/YAML

❌ **DON'T:**
- Crear splits aleatorios sin estratificación
- Mezclar train/test en feature engineering
- Modificar labels sin documentar

### 2. Feature Engineering

✅ **DO:**
- Combinar texto + ontología (mejora ~10%)
- Normalizar ontología si usas modelos sensibles a escala
- Aplicar feature selection si tienes >5000 features totales
- Validar que `texto_completo = titulo + texto` (no solo `texto_limpio`)

❌ **DON'T:**
- Usar solo ontología sin texto (F1 cae a ~0.45)
- Aplicar PCA a features ontológicas (pierdes interpretabilidad)
- Ignorar sparsity (17.95% activación promedio)

### 3. Evaluación

✅ **DO:**
- Usar F1-macro como métrica principal (dataset desbalanceado)
- Reportar métricas por clase (Negativo/Neutro/Positivo)
- Calcular intervalo de confianza (bootstrap o CV)
- Comparar contra baseline TF-IDF (F1~0.5653)

❌ **DON'T:**
- Usar accuracy como única métrica (sesgada por clase mayoritaria)
- Reportar solo F1-weighted (esconde problemas en clase minoritaria)
- Comparar sin baseline reproducible

### 4. Interpretabilidad

✅ **DO:**
- Analizar importancia de features (SHAP, coeficientes)
- Inspeccionar posts donde ontología cambió predicción
- Validar que features ontológicas tienen sentido semántico
- Documentar por qué cierta feature es relevante

❌ **DON'T:**
- Usar modelos 100% black-box sin análisis post-hoc
- Ignorar casos donde ontología empeora predicción
- Asumir que más features = mejor modelo

### 5. Validación

✅ **DO:**
- Validar en set de test INDEPENDIENTE
- Aplicar cross-validation para robustez
- Verificar que mejora es estadísticamente significativa
- Analizar errores cualitativamente (matriz confusión)

❌ **DON'T:**
- Optimizar hiperparámetros en test set
- Reportar mejores resultados de múltiples runs sin corrección
- Ignorar variance entre folds de CV

---

## 📚 Referencias Bibliográficas

### Ontologías y NLP

1. **Cambria, E., et al. (2018).** "Affective Computing and Sentiment Analysis." *IEEE Intelligent Systems*, 31(2), 102-107.
   - Fundamentos de sentiment analysis con ontologías afectivas

2. **Dragoni, M., et al. (2018).** "OntoSenticNet: A Commonsense Ontology for Sentiment Analysis." *IEEE Intelligent Systems*, 33(3), 77-85.
   - Ontologías para análisis de sentimiento en dominios específicos

3. **Speer, R., Chin, J., & Havasi, C. (2017).** "ConceptNet 5.5: An Open Multilingual Graph of General Knowledge." *AAAI Conference on Artificial Intelligence*.
   - Grafos de conocimiento para enriquecimiento semántico

### Sentiment Analysis

4. **Socher, R., et al. (2013).** "Recursive Deep Models for Semantic Compositionality Over a Sentiment Treebank." *EMNLP*, 1631-1642.
   - Stanford Sentiment Treebank - benchmark clásico

5. **Mohammad, S., & Turney, P. (2013).** "Crowdsourcing a Word-Emotion Association Lexicon." *Computational Intelligence*, 29(3), 436-465.
   - NRC Emotion Lexicon - base para detección de emociones

6. **Kiritchenko, S., Zhu, X., & Mohammad, S. (2014).** "Sentiment Analysis of Short Informal Texts." *Journal of Artificial Intelligence Research*, 50, 723-762.
   - Sentiment analysis en textos cortos (similar a posts de Reddit)

### Context-Aware Sentiment

7. **Taboada, M., et al. (2011).** "Lexicon-Based Methods for Sentiment Analysis." *Computational Linguistics*, 37(2), 267-307.
   - SO-CAL: Sentiment con análisis contextual y modificadores

8. **Poria, S., et al. (2018).** "Aspect Extraction for Opinion Mining with a Deep Convolutional Neural Network." *Knowledge-Based Systems*, 108, 42-49.
   - Aspect-based sentiment con deep learning

### Domain-Specific Analysis

9. **Baccianella, S., Esuli, A., & Sebastiani, F. (2010).** "SentiWordNet 3.0: An Enhanced Lexical Resource for Sentiment Analysis and Opinion Mining." *LREC*, 10, 2200-2204.
   - SentiWordNet - léxico de sentimiento basado en WordNet

10. **Hogenboom, A., et al. (2015).** "A Multi-Level Ontology-Based Approach for Sentiment Analysis of Social Media Content." *Information Processing & Management*, 51(6), 749-765.
    - Ontologías multi-nivel para redes sociales

### Feature Engineering

11. **Rong, X. (2014).** "word2vec Parameter Learning Explained." *arXiv preprint arXiv:1411.2738*.
    - Embeddings vs features simbólicas

12. **Bengio, Y., Courville, A., & Vincent, P. (2013).** "Representation Learning: A Review and New Perspectives." *IEEE TPAMI*, 35(8), 1798-1828.
    - Representaciones aprendidas vs hand-crafted features

### Imbalanced Classification

13. **Chawla, N., et al. (2002).** "SMOTE: Synthetic Minority Over-sampling Technique." *JAIR*, 16, 321-357.
    - Técnica SMOTE para datasets desbalanceados

14. **Lin, T., et al. (2017).** "Focal Loss for Dense Object Detection." *ICCV*, 2980-2988.
    - Focal loss para deep learning con clases desbalanceadas

### Hybrid Models

15. **Tang, D., et al. (2014).** "Learning Sentiment-Specific Word Embedding for Twitter Sentiment Classification." *ACL*, 1555-1565.
    - Embeddings específicos de sentimiento

16. **Baziotis, C., et al. (2017).** "DataStories at SemEval-2017 Task 4: Deep LSTM with Attention for Message-level and Topic-based Sentiment Analysis." *SemEval@ACL*, 747-754.
    - Arquitecturas híbridas para sentiment analysis

### Evaluation Metrics

17. **Sokolova, M., & Lapalme, G. (2009).** "A Systematic Analysis of Performance Measures for Classification Tasks." *Information Processing & Management*, 45(4), 427-437.
    - Guía completa de métricas de evaluación

---

## 📞 Soporte y Contacto

**Problemas comunes:**

1. **Error: "KeyError: 'ont_domain_1_InteligenciaArtificial'"**
   - Causa: Versión incorrecta del dataset
   - Solución: Verificar que usas `gold_enriched_ontology.parquet` (v04.1)

2. **F1-Macro < 0.55 (peor que baseline)**
   - Causa: No combinaste TF-IDF + ontología
   - Solución: Usar `hstack([tfidf, ontology])` como en ejemplos

3. **MemoryError al cargar dataset**
   - Causa: Dataset completo en RAM
   - Solución: Usar `pd.read_parquet(columns=[...])` para cargar solo columnas necesarias

**Notebooks relacionados:**
- `notebooks/ENR_GLD_enrichment_01.ipynb` - Regeneración del dataset
- `notebooks/ENR_GLD_enrichment_validation_01.ipynb` - Validación completa v05

**Scripts de ejemplo:**
- `src/ontology/quick_start_gold_enrichment.py` - Quick start básico
- `ejemplos/quick_start_gold_v05_expanded.py` - Validación original

---

**Última actualización:** 2025-11-12  
**Versión documento:** 1.0  
**Autor:** Felipe Rosero
