# 📚 Guía de Uso del Dataset Gold Enriquecido v05

> **Dataset**: `data/gold/gold_enriched_ontology_v05.parquet`  
> **Versión**: v05  
> **Cobertura Ontológica**: 91.76%  
> **Filas**: 1,614  
> **Columnas**: 127  
> **SHA-256**: `2d016aa3d3db404ad82f04d7a1477b655792731e63651a013df5fb182b369b87`

---

## 📖 Índice

1. [Vista General del Dataset](#-vista-general-del-dataset)
2. [Estructura de Columnas](#-estructura-de-columnas)
3. [Features Ontológicas](#-features-ontológicas)
4. [Identificar Enriquecimiento](#-cómo-identificar-qué-está-enriquecido)
5. [Estrategia de Fallback](#-estrategia-de-fallback)
6. [Casos de Uso](#-casos-de-uso)
7. [Ejemplos de Código](#-ejemplos-de-código)
8. [Mejores Prácticas](#-mejores-prácticas)
9. [Troubleshooting](#-troubleshooting)

---

## 🎯 Vista General del Dataset

### ¿Qué es este dataset?

Este es el **dataset Gold v05** con enriquecimiento ontológico completo para análisis de sentimiento en posts de Reddit sobre Inteligencia Artificial y tecnología. Combina:

- **Datos base**: Posts originales de Reddit (texto, metadata)
- **Labels**: Sentimiento anotado manualmente (negativo=0, neutro=1, positivo=2)
- **Features baseline**: Métricas básicas de texto
- **Features ontológicas**: 37 características derivadas de una ontología OWL/SKOS

### Estadísticas Clave

| Métrica | Valor | Descripción |
|---------|-------|-------------|
| **Total Posts** | 1,614 | 100% preservados sin pérdida de datos |
| **Posts CON ontología** | 1,481 (91.76%) | Enriquecidos con features semánticas |
| **Posts SIN ontología** | 133 (8.24%) | Fallback con `ont_*=0.0` |
| **Columnas totales** | 127 | Texto + metadata + baseline + ontología + labels + split |
| **Features ontológicas** | 37 | Todas prefijadas con `ont_*` |
| **Distribución de splits** | 60/20/20 | Train=968, Val=323, Test=323 |
| **Distribución de labels** | 242/561/811 | Negativo/Neutro/Positivo |

---

## 🗂️ Estructura de Columnas

Las 127 columnas están organizadas en **6 grupos funcionales**:

### 1️⃣ Identificadores (2 columnas)
```python
['id', 'post_number']
```
- **`id`**: Identificador único de Reddit (ej: `"t3_abc123"`)
- **`post_number`**: Índice numérico secuencial

### 2️⃣ Texto y Metadata (10 columnas)
```python
['titulo', 'texto', 'texto_completo', 'autor', 'subreddit_nombre', 
 'fecha_creacion', 'puntaje', 'total_comentarios', 'url', 'is_adult']
```
- **`texto_completo`**: Concatenación de `titulo + " " + texto` (principal para análisis)
- **Metadata**: Autor, subreddit, fecha, engagement

### 3️⃣ Features Baseline (15 columnas)
```python
['bsl_char_count', 'bsl_word_count', 'bsl_avg_word_len', 
 'bsl_sentence_count', 'bsl_avg_sentence_len', 'bsl_exclamation_count',
 'bsl_question_count', 'bsl_uppercase_ratio', 'bsl_digit_ratio',
 'bsl_punct_ratio', 'bsl_special_char_ratio', 'bsl_url_count',
 'bsl_emoji_count', 'bsl_mention_count', 'bsl_hashtag_count']
```
- Métricas lingüísticas básicas
- Útiles como features complementarias

### 4️⃣ **Features Ontológicas (37 columnas)** ⭐

Todas las columnas que empiezan con `ont_*` son features derivadas de la ontología.

#### a) **Conceptos de Dominio (10 columnas)**
```python
['ont_domain_1_InteligenciaArtificial',
 'ont_domain_2_AprendizajeAutomatico',
 'ont_domain_3_Tecnologia',
 'ont_domain_4_Datos',
 'ont_domain_5_Algoritmo',
 'ont_domain_6_Robot',
 'ont_domain_7_Automatizacion',
 'ont_domain_8_Etica',
 'ont_domain_9_Innovacion',
 'ont_domain_10_Futuro']
```
- **Valores**: Frecuencia de menciones del concepto (0.0 si no detectado)
- **Ejemplo**: Si un post menciona "machine learning" 2 veces → `ont_domain_2_AprendizajeAutomatico=2.0`

#### b) **Emociones VAD (4 columnas)**
```python
['ont_emocion_1_miedo',
 'ont_emocion_2_ira',
 'ont_emocion_3_alegria',
 'ont_emocion_4_tristeza']
```
- **Valores**: Frecuencia de términos emocionales detectados
- Basadas en modelo VAD (Valencia, Arousal, Dominancia)

#### c) **Modificadores de Polaridad (3 columnas)**
```python
['ont_modifier_intensifier',    # Ej: "muy", "extremadamente"
 'ont_modifier_negation',        # Ej: "no", "nunca"
 'ont_modifier_diminisher']      # Ej: "apenas", "algo"
```
- **Valores**: Frecuencia de modificadores
- Capturan matices del sentimiento

#### d) **Métricas Compuestas (20 columnas)**
```python
# Densidades normalizadas
['ont_domain_density', 'ont_emotion_density', 'ont_modifier_density']

# Diversidad (conceptos únicos)
['ont_domain_diversity', 'ont_emotion_diversity']

# Ratios de polaridad
['ont_emotion_ratio_positive',  # alegria / total_emociones
 'ont_emotion_ratio_negative',  # (miedo+ira+tristeza) / total
 'ont_modifier_ratio_intensifier',
 'ont_modifier_ratio_negation',
 'ont_modifier_ratio_diminisher']

# Balance y complejidad
['ont_emotion_balance',         # Gini de emociones
 'ont_complexity_score']        # Interacción dominios × modificadores

# Emociones VAD agregadas
['ont_avg_valence', 'ont_avg_arousal', 'ont_avg_dominance',
 'ont_total_valence', 'ont_total_arousal', 'ont_total_dominance']

# Conteo activo
['ont_domain_active_count',     # Dominios con valor > 0
 'ont_emotion_active_count']    # Emociones con valor > 0

# Flag de detección
['ont_has_ontology_elements']   # 1.0 si cualquier ont_* > 0, else 0.0
```

### 5️⃣ Labels y Split (3 columnas)
```python
['sentiment_label', 'split', 'is_balanced']
```
- **`sentiment_label`**: {0: negativo, 1: neutro, 2: positivo}
- **`split`**: {"train", "val", "test"}
- **`is_balanced`**: Boolean (siempre `False` en v05)

### 6️⃣ Columnas Legacy (62 columnas)
```python
['ontology_concepts', 'ontology_sentiment', 'ontology_modifiers',
 'total_ontology_score', 'is_spoiler', ...]
```
- Mantienen compatibilidad con versiones anteriores
- **Recomendación**: Usar columnas `ont_*` en lugar de estas

---

## 🔍 Features Ontológicas

### Ontología v04: Arquitectura

La ontología está estructurada en **4 módulos OWL/SKOS**:

```
data/gold/ontology/
├── rr-core.ttl        # Clases base y propiedades
├── rr-sentiment.ttl   # Emociones y polaridad
├── rr-domain.ttl      # Dominios específicos (IA, tecnología)
└── rr-shapes.ttl      # Validación SHACL
```

**Características**:
- 750 triples RDF
- 119 mappings SKOS (términos español/inglés)
- 10 conceptos de dominio
- 4 emociones + 3 modificadores
- Validación automática con SHACL

### ¿Cómo se Generan las Features?

El enriquecimiento se realiza mediante **OntologyEnricher**:

```python
from src.ontology.enricher import OntologyEnricher

enricher = OntologyEnricher(ontology_path="data/gold/ontology/")
features = enricher.enrich_text("Machine learning is transforming AI")
```

**Pipeline**:
1. **Detección de términos**: Busca términos SKOS en el texto (case-insensitive)
2. **Conteo**: Frecuencia de cada concepto/emoción/modificador
3. **Cálculo de métricas**: Densidades, ratios, diversidad
4. **Agregación VAD**: Promedios y totales de emociones
5. **Fallback**: Si ningún término detectado → todas `ont_*=0.0`

---

## 🎯 Cómo Identificar qué está Enriquecido

### Método 1: Columna Indicadora

La columna **`ont_has_ontology_elements`** es el indicador maestro:

```python
import pandas as pd

df = pd.read_parquet("data/gold/gold_enriched_ontology_v05.parquet")

# Posts con enriquecimiento ontológico
df_enriched = df[df['ont_has_ontology_elements'] > 0]
print(f"Posts enriquecidos: {len(df_enriched)} ({100*len(df_enriched)/len(df):.2f}%)")
# Output: Posts enriquecidos: 1,481 (91.76%)

# Posts sin enriquecimiento (fallback)
df_fallback = df[df['ont_has_ontology_elements'] == 0]
print(f"Posts fallback: {len(df_fallback)} ({100*len(df_fallback)/len(df):.2f}%)")
# Output: Posts fallback: 133 (8.24%)
```

### Método 2: Detección por Columnas Específicas

Verificar cualquier columna `ont_*`:

```python
# Verificar por dominios
df_with_ia = df[df['ont_domain_1_InteligenciaArtificial'] > 0]
print(f"Posts con concepto IA: {len(df_with_ia)}")
# Output: Posts con concepto IA: 232

# Verificar por emociones
df_with_emotions = df[
    (df['ont_emocion_1_miedo'] > 0) |
    (df['ont_emocion_2_ira'] > 0) |
    (df['ont_emocion_3_alegria'] > 0) |
    (df['ont_emocion_4_tristeza'] > 0)
]
print(f"Posts con emociones: {len(df_with_emotions)}")
```

### Método 3: Análisis de Actividad

Columnas de conteo activo:

```python
# Cuántos dominios tiene cada post
domain_activity = df['ont_domain_active_count'].value_counts().sort_index()
print("Distribución de dominios activos:")
print(domain_activity)

# Output ejemplo:
# 0.0    133  <- Posts sin ontología
# 1.0   1291  <- Posts con 1 dominio
# 2.0    150  <- Posts con 2 dominios
# 3.0     35  <- Posts con 3 dominios
# ...
```

### Método 4: Visualización

```python
import matplotlib.pyplot as plt

# Distribución de conceptos por post
concepts_per_post = df.apply(lambda row: sum(
    row[col] > 0 for col in df.columns if col.startswith('ont_domain_')
), axis=1)

plt.figure(figsize=(10, 5))
concepts_per_post.value_counts().sort_index().plot(kind='bar')
plt.title("Distribución de Conceptos por Post")
plt.xlabel("Número de Conceptos Detectados")
plt.ylabel("Cantidad de Posts")
plt.show()
```

---

## 🛡️ Estrategia de Fallback

### ¿Qué es el Fallback?

**Fallback**: Cuando un post NO tiene términos ontológicos detectados, **todas** las columnas `ont_*` se establecen en `0.0` (no NaN, no eliminado).

### ¿Por qué usar Fallback en lugar de eliminar?

| Enfoque | Ventajas | Desventajas |
|---------|----------|-------------|
| **Eliminar posts sin ontología** | Dataset más "puro" ontológicamente | ❌ Pérdida de datos (8.24%)<br>❌ Sesgo de selección<br>❌ Reduce tamaño del dataset |
| **Fallback (v05)** | ✅ Sin pérdida de datos (100% preservado)<br>✅ Modelo aprende cuándo NO hay ontología<br>✅ Features baseline siguen útiles | Ruido en features ontológicas |

### Estadísticas de Fallback

```python
# 133 posts sin ontología (8.24%)
# Estos posts tienen:
# - ont_* = 0.0 (todas las 37 features)
# - bsl_* con valores normales (features baseline intactas)
# - sentiment_label asignado correctamente

# Verificar posts fallback
df_fallback = df[df['ont_has_ontology_elements'] == 0]
print(df_fallback[['texto_completo', 'sentiment_label']].head())
```

### Implicaciones para Modelado

1. **Modelos con regularización** (Ridge, Lasso, Elastic Net):
   - Aprenden automáticamente a ignorar features `ont_*=0` cuando no aportan
   
2. **Árboles de decisión** (Random Forest, XGBoost):
   - Splits naturales en `ont_has_ontology_elements > 0` vs `== 0`
   - Features baseline toman relevancia en rama fallback
   
3. **Redes neuronales**:
   - Capas pueden aprender patrones "con ontología" vs "sin ontología"
   - Útil tener indicador `ont_has_ontology_elements` como feature

---

## 💡 Casos de Uso

### 1. Clasificación de Sentimiento (Híbrido)

Combinar TF-IDF + features ontológicas:

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
import pandas as pd
import numpy as np

# Cargar dataset
df = pd.read_parquet("data/gold/gold_enriched_ontology_v05.parquet")

# Split train/val/test
train = df[df['split'] == 'train']
val = df[df['split'] == 'val']
test = df[df['split'] == 'test']

# Features TF-IDF
tfidf = TfidfVectorizer(max_features=1000)
X_train_tfidf = tfidf.fit_transform(train['texto_completo'])
X_val_tfidf = tfidf.transform(val['texto_completo'])

# Features ontológicas
ont_cols = [col for col in df.columns if col.startswith('ont_')]
X_train_ont = train[ont_cols].values
X_val_ont = val[ont_cols].values

# Normalizar ontológicas
scaler = StandardScaler()
X_train_ont_scaled = scaler.fit_transform(X_train_ont)
X_val_ont_scaled = scaler.transform(X_val_ont)

# Concatenar features
from scipy.sparse import hstack
X_train_hybrid = hstack([X_train_tfidf, X_train_ont_scaled])
X_val_hybrid = hstack([X_val_tfidf, X_val_ont_scaled])

# Entrenar modelo
model = LogisticRegression(max_iter=1000, class_weight='balanced')
model.fit(X_train_hybrid, train['sentiment_label'])

# Evaluar
from sklearn.metrics import classification_report
y_pred = model.predict(X_val_hybrid)
print(classification_report(val['sentiment_label'], y_pred))
```

### 2. Análisis de Importancia de Features Ontológicas

```python
from sklearn.ensemble import RandomForestClassifier

# Solo features ontológicas
X_train_ont = train[ont_cols]
y_train = train['sentiment_label']

# Entrenar Random Forest
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train_ont, y_train)

# Top 10 features más importantes
importances = pd.DataFrame({
    'feature': ont_cols,
    'importance': rf.feature_importances_
}).sort_values('importance', ascending=False)

print("Top 10 Features Ontológicas:")
print(importances.head(10))
```

### 3. Análisis Semántico por Dominio

```python
# Comparar posts de IA vs posts de Ética
df_ia = df[df['ont_domain_1_InteligenciaArtificial'] > 0]
df_ethics = df[df['ont_domain_8_Etica'] > 0]

print(f"Posts con IA: {len(df_ia)}")
print(f"  - Sentimiento promedio: {df_ia['sentiment_label'].mean():.2f}")
print(f"  - Emoción alegría promedio: {df_ia['ont_emocion_3_alegria'].mean():.2f}")

print(f"\nPosts con Ética: {len(df_ethics)}")
print(f"  - Sentimiento promedio: {df_ethics['sentiment_label'].mean():.2f}")
print(f"  - Emoción miedo promedio: {df_ethics['ont_emocion_1_miedo'].mean():.2f}")
```

### 4. Fine-tuning de Transformers con Features Ontológicas

```python
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

# Cargar modelo pre-entrenado
model_name = "xlm-roberta-base"
tokenizer = AutoTokenizer.from_pretrained(model_name)

# Tokenizar texto
train_encodings = tokenizer(
    train['texto_completo'].tolist(),
    truncation=True,
    padding=True,
    max_length=128
)

# Agregar features ontológicas como metadata
class DatasetWithOntology(torch.utils.data.Dataset):
    def __init__(self, encodings, labels, ont_features):
        self.encodings = encodings
        self.labels = labels
        self.ont_features = ont_features
    
    def __getitem__(self, idx):
        item = {key: torch.tensor(val[idx]) for key, val in self.encodings.items()}
        item['labels'] = torch.tensor(self.labels[idx])
        item['ont_features'] = torch.tensor(self.ont_features[idx], dtype=torch.float)
        return item
    
    def __len__(self):
        return len(self.labels)

# Crear dataset
train_dataset = DatasetWithOntology(
    train_encodings,
    train['sentiment_label'].tolist(),
    train[ont_cols].values
)

# Fine-tuning con Trainer API (requiere modelo custom con cabezal híbrido)
```

### 5. Detección de Casos Edge

```python
# Posts con alta complejidad ontológica
high_complexity = df[df['ont_complexity_score'] > df['ont_complexity_score'].quantile(0.9)]
print(f"Posts con alta complejidad: {len(high_complexity)}")
print(high_complexity[['texto_completo', 'ont_complexity_score']].head())

# Posts con emociones contradictorias
contradictory = df[
    (df['ont_emocion_3_alegria'] > 0) & 
    (df['ont_emocion_1_miedo'] > 0)
]
print(f"\nPosts con alegría Y miedo: {len(contradictory)}")

# Posts con negación + sentimiento positivo (potencial sarcasmo)
sarcasm_candidates = df[
    (df['ont_modifier_negation'] > 0) &
    (df['sentiment_label'] == 2)  # positivo
]
print(f"\nCandidatos a sarcasmo: {len(sarcasm_candidates)}")
```

---

## 💻 Ejemplos de Código

### Cargar Dataset

```python
import pandas as pd
import json

# Cargar parquet
df = pd.read_parquet("data/gold/gold_enriched_ontology_v05.parquet")

# Cargar metadata
with open("data/gold/gold_enriched_ontology_v05_metadata.json") as f:
    metadata = json.load(f)

print(f"Dataset: {len(df)} filas × {len(df.columns)} columnas")
print(f"Cobertura ontológica: {metadata['ontology_stats']['coverage_pct']}%")
print(f"SHA-256: {metadata['quality']['sha256_hash']}")
```

### Inspeccionar Estructura

```python
# Ver tipos de columnas
print(df.dtypes)

# Identificar grupos de columnas
id_cols = [c for c in df.columns if c in ['id', 'post_number']]
text_cols = [c for c in df.columns if c in ['titulo', 'texto', 'texto_completo']]
baseline_cols = [c for c in df.columns if c.startswith('bsl_')]
ontology_cols = [c for c in df.columns if c.startswith('ont_')]
label_cols = [c for c in df.columns if c in ['sentiment_label', 'split', 'is_balanced']]

print(f"Identificadores: {len(id_cols)}")
print(f"Texto/Metadata: {len(text_cols)}")
print(f"Baseline: {len(baseline_cols)}")
print(f"Ontológicas: {len(ontology_cols)}")
print(f"Labels/Split: {len(label_cols)}")
```

### Estadísticas Básicas

```python
# Distribución de sentimiento
print("Distribución de sentimiento:")
print(df['sentiment_label'].value_counts().sort_index())
# Output:
# 0    242  (negativo)
# 1    561  (neutro)
# 2    811  (positivo)

# Distribución de splits
print("\nDistribución de splits:")
print(df['split'].value_counts())
# Output:
# train    968
# val      323
# test     323

# Cobertura por split
for split in ['train', 'val', 'test']:
    split_df = df[df['split'] == split]
    coverage = 100 * (split_df['ont_has_ontology_elements'] > 0).sum() / len(split_df)
    print(f"{split}: {coverage:.2f}% cobertura")
```

### Filtrar por Enriquecimiento

```python
# Solo posts enriquecidos
df_enriched = df[df['ont_has_ontology_elements'] > 0].copy()
print(f"Posts enriquecidos: {len(df_enriched)}")

# Solo posts con concepto específico
df_ml = df[df['ont_domain_2_AprendizajeAutomatico'] > 0].copy()
print(f"Posts sobre Machine Learning: {len(df_ml)}")

# Posts con al menos 2 dominios
df_multi_domain = df[df['ont_domain_active_count'] >= 2].copy()
print(f"Posts multi-dominio: {len(df_multi_domain)}")
```

### Análisis de Correlaciones

```python
import seaborn as sns
import matplotlib.pyplot as plt

# Correlación entre features ontológicas y sentimiento
ont_cols = [c for c in df.columns if c.startswith('ont_')]
correlations = df[ont_cols + ['sentiment_label']].corr()['sentiment_label'].drop('sentiment_label').sort_values(ascending=False)

print("Top 10 features correlacionadas con sentimiento:")
print(correlations.head(10))

# Heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(
    df[ont_cols[:20] + ['sentiment_label']].corr(),
    cmap='coolwarm',
    center=0,
    annot=False
)
plt.title("Correlaciones: Features Ontológicas vs Sentimiento")
plt.tight_layout()
plt.show()
```

---

## 🎓 Mejores Prácticas

### ✅ DO's (Recomendaciones)

1. **Siempre verificar cobertura antes de modelar**:
   ```python
   coverage = (df['ont_has_ontology_elements'] > 0).mean()
   print(f"Cobertura: {100*coverage:.2f}%")
   ```

2. **Normalizar features ontológicas**:
   ```python
   from sklearn.preprocessing import StandardScaler
   scaler = StandardScaler()
   df[ont_cols] = scaler.fit_transform(df[ont_cols])
   ```

3. **Usar `ont_has_ontology_elements` como feature**:
   - Ayuda al modelo a distinguir contextos con/sin ontología

4. **Validar splits sin overlap**:
   ```python
   train_ids = set(df[df['split']=='train']['id'])
   val_ids = set(df[df['split']=='val']['id'])
   assert len(train_ids & val_ids) == 0, "Overlap detectado!"
   ```

5. **Inspeccionar posts fallback**:
   ```python
   df_fallback = df[df['ont_has_ontology_elements'] == 0]
   print(df_fallback[['texto_completo', 'sentiment_label']].sample(5))
   ```

6. **Comparar modelos baseline vs enriched**:
   ```python
   # Baseline: solo TF-IDF
   # Enriched: TF-IDF + ont_*
   # Comparar F1-macro
   ```

### ❌ DON'Ts (Errores Comunes)

1. **NO eliminar posts con `ont_*=0`**:
   - Son 133 posts válidos con labels correctos
   - Features baseline siguen siendo útiles

2. **NO usar métricas de cobertura incorrectas**:
   ```python
   # ❌ INCORRECTO: Solo cuenta InteligenciaArtificial
   coverage_wrong = (df['ont_domain_1_InteligenciaArtificial'] > 0).mean()
   
   # ✅ CORRECTO: Cuenta cualquier concepto
   coverage_correct = (df['ont_has_ontology_elements'] > 0).mean()
   ```

3. **NO asumir que `ont_*=0` significa NaN**:
   - `0.0` es un valor válido (no detectado)
   - NO hay NaN en columnas `ont_*`

4. **NO mezclar columnas legacy con nuevas**:
   ```python
   # ❌ EVITAR: Columnas legacy
   # 'ontology_concepts', 'total_ontology_score'
   
   # ✅ USAR: Columnas ont_*
   # 'ont_domain_*', 'ont_emocion_*', etc.
   ```

5. **NO ignorar validaciones del metadata**:
   ```python
   # Verificar integridad
   assert metadata['quality']['no_data_loss'] == True
   assert metadata['quality']['no_nan_in_ontology'] == True
   ```

---

## 🔧 Troubleshooting

### Problema 1: "Cobertura parece baja"

**Síntoma**: Calculas cobertura y obtienes 14% o 26%

**Causa**: Estás usando métrica incorrecta

**Solución**:
```python
# ❌ INCORRECTO
coverage = (df['ont_domain_1_InteligenciaArtificial'] > 0).mean()  # Solo IA

# ✅ CORRECTO
coverage = (df['ont_has_ontology_elements'] > 0).mean()  # Todos los conceptos
print(f"Cobertura: {100*coverage:.2f}%")  # Debe ser ~91.76%
```

### Problema 2: "Hay NaN en features ontológicas"

**Síntoma**: `df[ont_cols].isna().sum()` muestra valores

**Causa**: No debería haber NaN en v05

**Solución**:
```python
# Verificar
assert df[ont_cols].isna().sum().sum() == 0, "Hay NaN inesperados"

# Si hay NaN (no debería), aplicar fallback manual
df[ont_cols] = df[ont_cols].fillna(0.0)
```

### Problema 3: "No sé qué features usar"

**Síntoma**: Incertidumbre sobre qué columnas incluir

**Solución**:
```python
# Opción 1: Solo ontológicas (37 features)
features_ont = df[[c for c in df.columns if c.startswith('ont_')]]

# Opción 2: Solo baseline (15 features)
features_bsl = df[[c for c in df.columns if c.startswith('bsl_')]]

# Opción 3: Híbrido (52 features)
features_hybrid = df[[c for c in df.columns if c.startswith(('ont_', 'bsl_'))]]

# Opción 4: Texto + ontológicas (para embeddings)
# texto_completo + ont_*
```

### Problema 4: "Modelo no mejora con ontología"

**Síntoma**: F1-macro similar con/sin features `ont_*`

**Diagnóstico**:
```python
# 1. Verificar cobertura en tu split
train = df[df['split'] == 'train']
train_coverage = (train['ont_has_ontology_elements'] > 0).mean()
print(f"Cobertura train: {100*train_coverage:.2f}%")

# 2. Verificar varianza de features
print(df[ont_cols].var().sort_values(ascending=False).head(10))

# 3. Verificar importancia
from sklearn.ensemble import RandomForestClassifier
rf = RandomForestClassifier()
rf.fit(train[ont_cols], train['sentiment_label'])
importances = pd.DataFrame({
    'feature': ont_cols,
    'importance': rf.feature_importances_
}).sort_values('importance', ascending=False)
print(importances.head(10))
```

**Soluciones**:
- Normalizar features ontológicas (StandardScaler)
- Usar regularización (L1/L2)
- Probar combinación TF-IDF + ont_*
- Verificar que no hay data leakage

### Problema 5: "No entiendo los valores de las features"

**Síntoma**: Valores como `ont_domain_1_InteligenciaArtificial=3.0` confusos

**Explicación**:
```python
# Valores = frecuencia de menciones
# Ejemplo:
texto = "AI and machine learning use AI techniques for AI applications"
# → ont_domain_1_InteligenciaArtificial = 3.0 (3 menciones de términos IA)

# Densidad = frecuencia / palabras totales
# Ejemplo:
# texto tiene 10 palabras, 3 términos IA
# → ont_domain_density = 3 / 10 = 0.3
```

**Verificación**:
```python
# Ver ejemplos concretos
sample = df[df['ont_domain_1_InteligenciaArtificial'] > 0].sample(5)
for _, row in sample.iterrows():
    print(f"Texto: {row['texto_completo'][:100]}...")
    print(f"IA frecuencia: {row['ont_domain_1_InteligenciaArtificial']}")
    print(f"IA densidad: {row['ont_domain_density']:.3f}")
    print("-" * 80)
```

---

## 📊 Resumen Rápido

| Pregunta | Respuesta |
|----------|-----------|
| **¿Cuántos posts tienen ontología?** | 1,481 (91.76%) |
| **¿Qué pasa con los 133 posts restantes?** | Fallback: `ont_*=0.0` (no eliminados) |
| **¿Cómo sé si un post está enriquecido?** | `df['ont_has_ontology_elements'] > 0` |
| **¿Cuántas features ontológicas hay?** | 37 (todas con prefijo `ont_*`) |
| **¿Hay NaN en columnas `ont_*`?** | NO, todos los valores son numéricos (0.0 si no detectado) |
| **¿Qué columnas debo usar?** | `ont_*` (nuevas) en lugar de legacy (`ontology_*`) |
| **¿Cómo combino con TF-IDF?** | Ver [Caso de Uso 1](#1-clasificación-de-sentimiento-híbrido) |
| **¿Puedo eliminar posts fallback?** | NO recomendado (pérdida de datos, sesgo) |
| **¿Qué es `ont_complexity_score`?** | Interacción dominios × modificadores (complejidad semántica) |
| **¿Las features están normalizadas?** | NO, debes normalizar tú (StandardScaler) |

---

## 📚 Referencias

- **Ontología v04**: `data/gold/ontology/rr-*.ttl`
- **Notebook de generación**: `notebooks/ENR_GLD_enrichment_validation_01.ipynb`
- **Metadata**: `data/gold/gold_enriched_ontology_v05_metadata.json`
- **Documentación ontología**: `Documents/Technical/DOCUMENTACION_ONTOLOGIA_v04.md`
- **Scripts de validación**: `scripts/validate_enrichment_quality_v04.py`

---

## 🔄 Historial de Versiones

| Versión | Fecha | Cambios |
|---------|-------|---------|
| **v05** | 2025-11-11 | ✅ Estrategia de fallback completa<br>✅ 100% preservación de datos (1,614 posts)<br>✅ 91.76% cobertura ontológica<br>✅ 37 features `ont_*`<br>✅ Sin NaN en columnas ontológicas |
| **v04** | 2025-11-10 | Ontología modular OWL/SKOS<br>Solo posts con ontología (420/1,614)<br>26% cobertura efectiva |
| **v01-v03** | 2025-11-09 | Versiones experimentales<br>Solo concepto InteligenciaArtificial<br>14% cobertura |

---

## 📧 Soporte

Para preguntas, issues o contribuciones, consulta:
- Notebook: `notebooks/ENR_GLD_enrichment_validation_01.ipynb`
- Documentación técnica: `Documents/Technical/`
- Scripts: `scripts/`

**Última actualización**: 2025-11-11  
**Versión dataset**: v05  
**SHA-256**: `2d016aa3d3db404ad82f04d7a1477b655792731e63651a013df5fb182b369b87`
