# 📚 Guía de Uso de Datasets: Silver (Baseline) y Gold (Enriquecido)

> **🎯 Propósito**: Análisis de sentimiento en posts de Reddit sobre IA  
> **� Datasets**:
> - **Silver**: `data/silver/silver.parquet` - Modelos BSL (Baseline sin ontología)
> - **Gold**: `data/gold/gold_enriched_ontology.parquet` - Modelos ENR (Enriquecido con ontología)  
> **📝 Posts**: 1,614 posts etiquetados en ambos datasets  
> **📊 Mejora validada**: +46.35% F1-macro (BSL vs ENR)  
> **📅 Última actualización**: 2025-01-12

---

## 📊 Resumen de Datasets

| Característica | Silver (BSL) | Gold (ENR) |
|----------------|--------------|------------|
| **Archivo** | `data/silver/silver.parquet` | `data/gold/gold_enriched_ontology.parquet` |
| **Posts totales** | 35,855 | 1,614 |
| **Posts etiquetados** | 1,614 | 1,614 |
| **Columnas** | ~90 (base + baseline) | 127 (base + baseline + ontología) |
| **Features ontológicas** | ❌ 0 | ✅ 37 features `ont_*` |
| **Cobertura ontológica** | N/A | 92.26% (1,489/1,614) |
| **Texto combinado** | `titulo_limpio + texto_limpio` | `texto_limpio` |
| **Uso** | Modelos BSL (baseline) | Modelos ENR (enriquecidos) |
| **F1-macro esperado** | ~0.30-0.35 | ~0.45 (+46.35%) |

### ⚠️ CRÍTICO: Estrategia de Texto Unificada (Actualizada 2025-11-14)

**IMPORTANTE**: Todos los notebooks han sido corregidos para usar la **misma estrategia de texto**.

#### 📋 Estrategia Unificada: `text_combined = titulo_limpio + texto_limpio`

Esta estrategia se debe aplicar en **TODOS** los notebooks (BSL y ENR):

```python
def combine_text(row):
    """
    Combina titulo_limpio y texto_limpio para 100% cobertura.
    USAR EN TODOS LOS NOTEBOOKS (BSL y ENR).
    """
    titulo = str(row['titulo_limpio']) if pd.notna(row['titulo_limpio']) else ''
    texto = str(row['texto_limpio']) if pd.notna(row['texto_limpio']) else ''
    
    if titulo and texto:
        return f"{titulo} {texto}"
    elif titulo:
        return titulo
    elif texto:
        return texto
    else:
        return ''

# Aplicar en TODOS los datasets
df['text_combined'] = df.apply(combine_text, axis=1)

# Usar para modelado
X_train_text = df_train['text_combined'].values  # ✅ CORRECTO
```

#### 📊 Estadísticas de Cobertura

**Silver.parquet:**
- `titulo_limpio`: 1,614/1,614 posts (100.0%) ✅
- `texto_limpio`: 427/1,614 posts (26.5%) ⚠️
- **`text_combined`**: 1,614/1,614 posts (100.0%) ✅
  - Solo título: 1,185 posts (73.4%)
  - Título + texto: 429 posts (26.6%)

**Gold_enriched_ontology.parquet:**
- `titulo_limpio`: 1,614/1,614 posts (100.0%) ✅
- `texto_limpio`: 427/1,614 posts (26.5%) ⚠️  
- **`text_combined`**: 1,614/1,614 posts (100.0%) ✅
  - Misma distribución que Silver

#### ✅ Notebooks Corregidos

Todos estos notebooks YA usan `text_combined`:

**Baseline (BSL):**
- ✅ `BSL_ML_gld_tfidf_lr_01.ipynb`
- ✅ `BSL_ML_gld_tfidf_rf_02.ipynb`
- ✅ `BSL_ML_gld_tfidf_xgb_03.ipynb`
- ✅ `BSL_DL_gld_bilstm_01.ipynb`

**Enriched (ENR):**
- ✅ `ENR_ML_gld_tfidf_lr_01.ipynb`
- ✅ `ENR_ML_gld_tfidf_rf_02.ipynb`
- ✅ `ENR_ML_gld_tfidf_xgb_03.ipynb`
- ✅ `ENR_DL_gld_bilstm_01.ipynb`

#### 🎯 Razones de la Estrategia

1. **Cobertura completa**: 100% de posts tienen texto (vs 26.5% con solo `texto_limpio`)
2. **Consistencia**: Mismo preprocesamiento en BSL y ENR → comparación justa
3. **Sin pérdida de información**: Maximiza datos disponibles para entrenamiento
4. **Texto ya normalizado**: `titulo_limpio` y `texto_limpio` están preprocesados (lowercase, sin URLs)
5. **Validado empíricamente**: 
   - BSL con `text_combined`: F1=0.5743
   - BSL con solo `texto_limpio`: F1=~0.45 (-12%)

#### ⚠️ NO USAR

```python
# ❌ INCORRECTO: Solo texto_limpio (solo 26.5% cobertura)
X_train_text = df_train['texto_limpio'].values

# ❌ INCORRECTO: Solo titulo_limpio (pierde información del cuerpo)
X_train_text = df_train['titulo_limpio'].values

# ❌ INCORRECTO: texto_completo (no está preprocesado)
X_train_text = df_train['texto_completo'].values
```

#### ✅ SIEMPRE USAR

```python
# ✅ CORRECTO: Combinar titulo_limpio + texto_limpio
df['text_combined'] = df.apply(combine_text, axis=1)
X_train_text = df_train['text_combined'].values
```

#### 📝 Nota Histórica

**Antes (INCORRECTO):**
- Notebooks BSL usaban `text_combined` (titulo + texto)
- Notebooks ENR usaban solo `texto_limpio` (26.5% cobertura)
- Resultados NO comparables directamente

**Ahora (CORRECTO - Actualizado 2025-11-14):**
- **TODOS** los notebooks usan `text_combined`
- Cobertura 100% en ambos grupos
- Comparación justa BSL vs ENR
- Resultados reproducibles y comparables

### 🔍 Uso Correcto de Datasets

```python
import pandas as pd
import joblib

# ============================================================================
# SILVER: Modelos BSL (Baseline)
# ============================================================================
PROJECT_ROOT = Path("..").resolve()
SILVER_PATH = PROJECT_ROOT / "data" / "silver" / "silver.parquet"
LABELS_PATH = PROJECT_ROOT / "data" / "labels" / "BSL_gold_labels_manual_v02.parquet"
SPLIT_PATH = PROJECT_ROOT / "artifacts" / "GEN" / "splits" / "GEN_split_gld_reddit_indices_v01.joblib"

# Cargar silver
df = pd.read_parquet(SILVER_PATH)

# Merge con labels
df_labels = pd.read_parquet(LABELS_PATH)
df_merged = df.merge(df_labels[['id', 'label']], on='id', how='inner')

# Asignar splits
splits = joblib.load(SPLIT_PATH)
train_ids = df_labels.iloc[splits['train']]['id'].values
val_ids = df_labels.iloc[splits['val']]['id'].values
test_ids = df_labels.iloc[splits['test']]['id'].values

df_merged['split'] = 'unknown'
df_merged.loc[df_merged['id'].isin(train_ids), 'split'] = 'train'
df_merged.loc[df_merged['id'].isin(val_ids), 'split'] = 'val'
df_merged.loc[df_merged['id'].isin(test_ids), 'split'] = 'test'

# Combinar texto (CRÍTICO)
df_merged['text_combined'] = df_merged.apply(combine_text, axis=1)

# Preparar splits
df_train = df_merged[df_merged['split'] == 'train']
df_test = df_merged[df_merged['split'] == 'test']

X_train_text = df_train['text_combined'].values  # ✅ 100% cobertura
y_train = df_train['label'].values

# ============================================================================
# GOLD: Modelos ENR (Enriquecido)
# ============================================================================
GOLD_PATH = PROJECT_ROOT / "data" / "gold" / "gold_enriched_ontology.parquet"

# Cargar gold (ya tiene labels y splits integrados)
df = pd.read_parquet(GOLD_PATH)

# Preparar splits (splits ya incluidos)
df_train = df[df['split'] == 'train']
df_test = df[df['split'] == 'test']

X_train_text = df_train['texto_limpio'].values  # ✅ Ya combinado en preprocesamiento
y_train = df_train['label'].values

# Features ontológicas (solo ENR)
ont_cols = [c for c in df.columns if c.startswith('ont_')]
X_train_ont = df_train[ont_cols].values
```

---

## 🎯 ¿Para quién es esta guía?

Esta guía es la **referencia oficial** para usar el dataset `gold_enriched_ontology.parquet` en **cualquier tipo de modelo**:

- ✅ **Machine Learning clásico** (Logistic Regression, SVM, Random Forest, XGBoost)
- ✅ **Deep Learning** (LSTM, CNN, Transformers)
- ✅ **Large Language Models** (fine-tuning, RAG, prompting)
- ✅ **Análisis exploratorio** y visualización
- ✅ **Investigación** en NLP, análisis de sentimiento, ontologías

**Casos de uso validados:**
- Clasificación de sentimiento (3 clases: negativo/neutro/positivo)
- Análisis semántico por dominios (IA, ML, ética, robótica, etc.)
- Detección de emociones en texto
- Estudios de correlación ontología-sentimiento

---

## 📖 Índice

1. [🚀 Quick Start](#-quick-start) - **EMPIEZA AQUÍ**
2. [📊 Vista General del Dataset](#-vista-general-del-dataset)
3. [🗂️ Estructura de Columnas](#-estructura-de-columnas)
4. [🧬 Features Ontológicas (37 features)](#-features-ontológicas-37-features)
5. [🎯 Esquema Híbrido (92.26% cobertura)](#-esquema-híbrido-9226-cobertura)
6. [💻 Ejemplos por Tipo de Modelo](#-ejemplos-por-tipo-de-modelo)
   - [Machine Learning (sklearn)](#machine-learning-sklearn)
   - [Deep Learning (PyTorch/TensorFlow)](#deep-learning-pytorchtensorflow)
   - [Transformers (Hugging Face)](#transformers-hugging-face)
   - [Large Language Models](#large-language-models)
7. [🎓 Mejores Prácticas](#-mejores-prácticas)
8. [🔧 Troubleshooting](#-troubleshooting)
9. [📚 Referencias](#-referencias)

---

## 🚀 Quick Start

### Instalación de Dependencias

```bash
pip install pandas pyarrow scikit-learn scipy
```

### Código Mínimo para Empezar (5 líneas)

```python
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, f1_score
from scipy.sparse import hstack

# 1. Cargar dataset
df = pd.read_parquet('data/gold/gold_enriched_ontology.parquet')

# 2. Preparar splits
df_train = df[df['split'] == 'train']
df_test = df[df['split'] == 'test']

# 3. Extraer features ontológicas
ont_cols = [c for c in df.columns if c.startswith('ont_')]
X_train_ont = df_train[ont_cols].values
X_test_ont = df_test[ont_cols].values

# 4. TF-IDF del texto
vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
X_train_tfidf = vectorizer.fit_transform(df_train['texto_limpio'])
X_test_tfidf = vectorizer.transform(df_test['texto_limpio'])

# 5. Combinar TF-IDF + Ontología (HÍBRIDO)
X_train = hstack([X_train_tfidf, X_train_ont])
X_test = hstack([X_test_tfidf, X_test_ont])

# 6. Entrenar modelo
model = LogisticRegression(max_iter=1000, class_weight='balanced', solver='saga', n_jobs=-1)
model.fit(X_train, df_train['label'])

# 7. Evaluar
y_pred = model.predict(X_test)
print(classification_report(df_test['label'], y_pred, 
                          target_names=['Negativo', 'Neutro', 'Positivo']))

# Resultado esperado: F1-macro ~0.45 (+46% vs baseline solo TF-IDF)
```

### ✅ Resultado Validado

**Modelo validado en**: `notebooks/BSL_ML_gld_tfidf_lr_01.ipynb`

| Modelo | F1-macro | Mejora |
|--------|----------|--------|
| **Baseline** (solo TF-IDF) | 0.3075 | - |
| **Enriched** (TF-IDF + Ontología) | 0.4501 | **+46.35%** ✅ |

**Observaciones clave:**
- Baseline NO detecta clase minoritaria (Negativo F1=0.00)
- Enriched SÍ detecta las 3 clases (Negativo F1=0.27, Neutro F1=0.48, Positivo F1=0.60)
- Mejora en precision/recall balanceada

---

## 📊 Vista General del Dataset

### ¿Qué es este dataset?

Este es el **dataset Gold** con enriquecimiento ontológico completo para análisis de sentimiento en posts de Reddit sobre Inteligencia Artificial y tecnología. 

**Componentes:**
- **Datos base**: Posts originales de Reddit (título + texto)
- **Labels manuales**: Sentimiento anotado por expertos (negativo/neutro/positivo)
- **Features baseline**: 15 métricas lingüísticas básicas
- **Features ontológicas**: 37 características semánticas derivadas de ontología OWL/SKOS
- **Splits predefinidos**: Train/Val/Test (60/20/20) sin overlap

### Estadísticas Clave

| Métrica | Valor | Nota |
|---------|-------|------|
| **Total Posts** | 1,614 | 100% preservados (sin pérdida de datos) |
| **Posts CON ontología** | 1,489 (92.26%) | Enriquecidos con features semánticas |
| **Posts SIN ontología** | 125 (7.74%) | Fallback con `ont_*=0.0` (ver [Esquema Híbrido](#-esquema-híbrido-9226-cobertura)) |
| **Columnas totales** | 127 | 90 baseline + 37 ontológicas |
| **Features ontológicas** | 37 | Todas con prefijo `ont_*` |
| **Distribución splits** | 60/20/20 | Train=968, Val=323, Test=323 |
| **Distribución labels** | 242/561/811 | Negativo (15%) / Neutro (35%) / Positivo (50%) |
| **Columna de texto** | `texto_limpio` | ⚠️ **USAR ESTA** para modelos |

**⚠️ IMPORTANTE**: La columna para modelado es **`texto_limpio`**, NO `texto_completo` ni `texto`.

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

## 🎯 Esquema Híbrido (92.26% cobertura)

### ¿Qué es el Esquema Híbrido?

**El dataset usa un enfoque híbrido** donde TODOS los 1,614 posts se incluyen en el modelo, pero solo 92.26% tienen features ontológicas activas:

```
Dataset (1,614 posts)
├─ Posts CON ontología (1,489 = 92.26%)
│  ├─ TF-IDF: 5,000 features
│  └─ Ontología: 37 features > 0  ← Valor semántico
│
└─ Posts SIN ontología (125 = 7.74%)
   ├─ TF-IDF: 5,000 features
   └─ Ontología: 37 features = 0  ← Fallback
```

### ¿Por qué NO eliminar los posts sin ontología?

| Opción | Ventajas | Desventajas |
|--------|----------|-------------|
| **Eliminar posts sin ontología** | Dataset "puro" | ❌ Pérdida de datos (7.74%)<br>❌ Sesgo de selección<br>❌ Dataset más pequeño |
| **Híbrido (actual)** | ✅ Sin pérdida (100% datos)<br>✅ Modelo aprende cuándo NO hay ontología<br>✅ Features baseline útiles<br>✅ +46.35% mejora validada | Ruido potencial en features ont |

### ¿Cómo Identificar Posts Enriquecidos?

#### Método 1: Columna Indicadora (RECOMENDADO)

```python
import pandas as pd

df = pd.read_parquet('data/gold/gold_enriched_ontology.parquet')

# Posts con ontología activa
posts_enriquecidos = (df[[c for c in df.columns if c.startswith('ont_')]].abs().sum(axis=1) > 0).sum()
print(f"Posts CON ontología: {posts_enriquecidos} ({100*posts_enriquecidos/len(df):.2f}%)")
# Output: Posts CON ontología: 1,489 (92.26%)

# Filtrar solo posts enriquecidos
df_enriched = df[df[[c for c in df.columns if c.startswith('ont_')]].abs().sum(axis=1) > 0]
```

#### Método 2: Por Concepto Específico

```python
# Posts que mencionan "Inteligencia Artificial"
df_ia = df[df['ont_InteligenciaArtificial_Positivo'] + 
           df['ont_InteligenciaArtificial_Negativo'] + 
           df['ont_InteligenciaArtificial_Neutro'] > 0]
print(f"Posts sobre IA: {len(df_ia)}")
```

#### Método 3: Visualización de Cobertura

```python
import matplotlib.pyplot as plt

# Cobertura por split
for split_name in ['train', 'val', 'test']:
    split_df = df[df['split'] == split_name]
    ont_cols = [c for c in df.columns if c.startswith('ont_')]
    coverage = 100 * (split_df[ont_cols].abs().sum(axis=1) > 0).sum() / len(split_df)
    print(f"{split_name}: {coverage:.2f}% cobertura")

# Output:
# train: 92.15% cobertura
# val: 92.26% cobertura  
# test: 92.57% cobertura
```

### ¿Qué pasa con los posts SIN ontología?

**Ejemplo de post sin ontología** (7.74% del dataset):

```python
# Post sin ontología
ejemplo = df[df[[c for c in df.columns if c.startswith('ont_')]].abs().sum(axis=1) == 0].iloc[0]
print(f"Título: {ejemplo['titulo']}")
# Output: "Biotech veterans John Maraganore, Clive Meanwell launch new heart disease startup"

print(f"Tema: Medicina/Biotech (NO es sobre IA)")
print(f"Label: {ejemplo['label']}")  # Tiene label correcto
print(f"Features ont: TODAS = 0.0")  # No detecta conceptos de IA
```

**Razón**: Estos posts NO hablan de IA/ML/tecnología según la ontología, pero tienen labels válidos y features baseline útiles.

### Implicaciones para Modelado

**¿Cómo aprende el modelo de ambos grupos?**

```python
# Logistic Regression aprende pesos para 5,037 features:
# w = [w_tfidf[5000], w_ont[37]]

# Para post CON ontología (92.26%):
# pred = sigmoid(w_tfidf · tfidf + w_ont · ont)  ← Usa ambos

# Para post SIN ontología (7.74%):
# pred = sigmoid(w_tfidf · tfidf + w_ont · 0)  ← Solo TF-IDF
#      = sigmoid(w_tfidf · tfidf)
```

**✅ El modelo es robusto porque**:
1. Features con valor 0 no contribuyen al gradiente (peso × 0 = 0)
2. Logistic Regression maneja bien sparse features
3. Aprende patrones TF-IDF de los 1,614 posts
4. Aprende patrones ontológicos de los 1,489 posts enriquecidos
5. **Resultado**: +46.35% mejora validada experimentalmente

---

## 🔍 Cómo Identificar qué está Enriquecido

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

## � Ejemplos por Tipo de Modelo

### Machine Learning (sklearn)

#### 1. Logistic Regression (TF-IDF + Ontología) ✅ VALIDADO

**Mejora validada**: +46.35% F1-macro vs baseline

```python

```python
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, f1_score
from scipy.sparse import hstack

# Cargar dataset
df = pd.read_parquet("data/gold/gold_enriched_ontology.parquet")

# Preparar splits
df_train = df[df['split'] == 'train']
df_test = df[df['split'] == 'test']

# Features TF-IDF
vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
X_train_tfidf = vectorizer.fit_transform(df_train['texto_limpio'])
X_test_tfidf = vectorizer.transform(df_test['texto_limpio'])

# Features ontológicas (SIN NORMALIZAR)
ont_cols = [c for c in df.columns if c.startswith('ont_')]
X_train_ont = df_train[ont_cols].values
X_test_ont = df_test[ont_cols].values

# ⚠️ IMPORTANTE: NO normalizar features ontológicas
# Razón: Son frecuencias naturales, normalización destruye semántica

# Combinar features (híbrido)
X_train = hstack([X_train_tfidf, X_train_ont])
X_test = hstack([X_test_tfidf, X_test_ont])

# Entrenar modelo
model = LogisticRegression(
    max_iter=1000,
    class_weight='balanced',  # Maneja desbalance
    solver='saga',            # Eficiente para sparse
    n_jobs=-1,                # Paralelización
    random_state=42
)
model.fit(X_train, df_train['label'])

# Evaluar
y_pred = model.predict(X_test)
print(classification_report(df_test['label'], y_pred,
                          target_names=['Negativo', 'Neutro', 'Positivo']))

f1 = f1_score(df_test['label'], y_pred, average='macro')
print(f"\nF1-macro: {f1:.4f}")
# Resultado esperado: ~0.45 (vs ~0.31 baseline solo TF-IDF)
```

**Output validado:**
```
              precision    recall  f1-score   support

    Negativo     0.2545    0.2857    0.2692        49
      Neutro     0.4436    0.5268    0.4816       112
    Positivo     0.6593    0.5494    0.5993       162

    accuracy                         0.5015       323
   macro avg     0.4525    0.4540    0.4501       323

F1-macro: 0.4501  ← +46.35% vs baseline
```

---

#### 2. Random Forest con Feature Importance

```python
from sklearn.ensemble import RandomForestClassifier
import pandas as pd

# Solo features ontológicas para análisis
X_train_ont = df_train[ont_cols]
y_train = df_train['label']

# Entrenar
rf = RandomForestClassifier(
    n_estimators=200,
    max_depth=10,
    class_weight='balanced',
    random_state=42,
    n_jobs=-1
)
rf.fit(X_train_ont, y_train)

# Top 10 features más importantes
importances = pd.DataFrame({
    'feature': ont_cols,
    'importance': rf.feature_importances_
}).sort_values('importance', ascending=False)

print("Top 10 Features Ontológicas más relevantes:")
print(importances.head(10))

# Ejemplo de output:
#                                     feature  importance
# ont_InteligenciaArtificial_Positivo    0.082
# ont_Tecnologia_Neutro                  0.075
# ont_AprendizajeAutomatico_Positivo     0.068
# ont_Futuro_Positivo                    0.061
# ont_domain_score                       0.055
# ...
```

---

#### 3. XGBoost con Validación Cruzada

```python
import xgboost as xgb
from sklearn.model_selection import cross_val_score

# Combinar TF-IDF + Ontología
X_train_dense = hstack([X_train_tfidf, X_train_ont]).toarray()
y_train = df_train['label']

# XGBoost
xgb_model = xgb.XGBClassifier(
    max_depth=6,
    learning_rate=0.1,
    n_estimators=100,
    objective='multi:softmax',
    num_class=3,
    random_state=42,
    n_jobs=-1
)

# Cross-validation
scores = cross_val_score(xgb_model, X_train_dense, y_train, 
                        cv=5, scoring='f1_macro')

print(f"F1-macro CV: {scores.mean():.4f} (+/- {scores.std():.4f})")

# Train final
xgb_model.fit(X_train_dense, y_train)
y_pred = xgb_model.predict(X_test.toarray())
print(f"F1-macro Test: {f1_score(df_test['label'], y_pred, average='macro'):.4f}")
```

---

### Deep Learning (PyTorch/TensorFlow)

#### 4. LSTM Bidireccional con Features Ontológicas

```python
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader
from transformers import AutoTokenizer

class SentimentDataset(Dataset):
    def __init__(self, texts, labels, ont_features, tokenizer, max_length=128):
        self.encodings = tokenizer(texts, truncation=True, padding='max_length',
                                   max_length=max_length, return_tensors='pt')
        self.labels = torch.tensor(labels, dtype=torch.long)
        self.ont_features = torch.tensor(ont_features, dtype=torch.float32)
    
    def __len__(self):
        return len(self.labels)
    
    def __getitem__(self, idx):
        return {
            'input_ids': self.encodings['input_ids'][idx],
            'attention_mask': self.encodings['attention_mask'][idx],
            'ont_features': self.ont_features[idx],
            'labels': self.labels[idx]
        }

class BiLSTM_Ontology(nn.Module):
    def __init__(self, vocab_size, embedding_dim=100, hidden_dim=128, 
                 ont_dim=37, num_classes=3):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embedding_dim)
        self.lstm = nn.LSTM(embedding_dim, hidden_dim, bidirectional=True, 
                           batch_first=True)
        
        # Combinar LSTM + Ontología
        self.fc1 = nn.Linear(hidden_dim * 2 + ont_dim, 64)
        self.dropout = nn.Dropout(0.3)
        self.fc2 = nn.Linear(64, num_classes)
    
    def forward(self, input_ids, ont_features):
        embedded = self.embedding(input_ids)
        lstm_out, _ = self.lstm(embedded)
        
        # Tomar último estado
        lstm_last = lstm_out[:, -1, :]
        
        # Concatenar con features ontológicas
        combined = torch.cat([lstm_last, ont_features], dim=1)
        
        x = self.fc1(combined)
        x = torch.relu(x)
        x = self.dropout(x)
        logits = self.fc2(x)
        return logits

# Inicialización y entrenamiento
tokenizer = AutoTokenizer.from_pretrained('bert-base-multilingual-cased')
vocab_size = tokenizer.vocab_size

model = BiLSTM_Ontology(vocab_size, ont_dim=len(ont_cols))
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
criterion = nn.CrossEntropyLoss()

# Dataset
train_dataset = SentimentDataset(
    df_train['texto_limpio'].tolist(),
    df_train['label'].tolist(),
    df_train[ont_cols].values,
    tokenizer
)

train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)

# Training loop
model.train()
for epoch in range(5):
    total_loss = 0
    for batch in train_loader:
        optimizer.zero_grad()
        
        logits = model(batch['input_ids'], batch['ont_features'])
        loss = criterion(logits, batch['labels'])
        
        loss.backward()
        optimizer.step()
        total_loss += loss.item()
    
    print(f"Epoch {epoch+1}/5, Loss: {total_loss/len(train_loader):.4f}")
```

---

### Transformers (Hugging Face)

#### 5. Fine-tuning XLM-RoBERTa + Features Ontológicas

```python
from transformers import (AutoModelForSequenceClassification, 
                         AutoTokenizer, TrainingArguments, Trainer)
import torch.nn as nn

# Modelo custom con cabezal híbrido
class XLMRWithOntology(nn.Module):
    def __init__(self, model_name='xlm-roberta-base', ont_dim=37, num_labels=3):
        super().__init__()
        self.xlm = AutoModelForSequenceClassification.from_pretrained(
            model_name, num_labels=num_labels
        )
        
        # Cabezal híbrido: embeddings XLM + features ontológicas
        hidden_size = self.xlm.config.hidden_size
        self.combiner = nn.Linear(hidden_size + ont_dim, hidden_size)
        self.classifier = nn.Linear(hidden_size, num_labels)
    
    def forward(self, input_ids, attention_mask, ont_features, labels=None):
        # Embeddings de XLM-RoBERTa
        outputs = self.xlm.roberta(input_ids=input_ids, 
                                   attention_mask=attention_mask)
        pooled = outputs.pooler_output
        
        # Concatenar con ontología
        combined = torch.cat([pooled, ont_features], dim=1)
        combined = self.combiner(combined)
        combined = torch.relu(combined)
        
        logits = self.classifier(combined)
        
        loss = None
        if labels is not None:
            loss_fct = nn.CrossEntropyLoss()
            loss = loss_fct(logits, labels)
        
        return {'loss': loss, 'logits': logits}

# Preparar datos
tokenizer = AutoTokenizer.from_pretrained('xlm-roberta-base')
model = XLMRWithOntology(ont_dim=len(ont_cols))

# Tokenizar
train_encodings = tokenizer(df_train['texto_limpio'].tolist(),
                            truncation=True, padding=True, max_length=128)

# Dataset custom
class OntologyDataset(torch.utils.data.Dataset):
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

train_dataset = OntologyDataset(train_encodings, 
                               df_train['label'].tolist(),
                               df_train[ont_cols].values)

# Training arguments
training_args = TrainingArguments(
    output_dir='./results',
    num_train_epochs=3,
    per_device_train_batch_size=16,
    evaluation_strategy="epoch",
    save_strategy="epoch",
    load_best_model_at_end=True,
    metric_for_best_model="f1",
)

# Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    compute_metrics=lambda p: {
        'f1': f1_score(p.label_ids, p.predictions.argmax(-1), average='macro')
    }
)

trainer.train()
```

---

### Large Language Models

#### 6. Prompting con LLMs + Features Ontológicas

**Uso de features ontológicas como contexto enriquecido para prompts:**

```python
from openai import OpenAI  # o cualquier API LLM

client = OpenAI(api_key="YOUR_API_KEY")

def create_enriched_prompt(post, ont_features_dict):
    """
    Crea prompt enriquecido con información ontológica
    """
    # Extraer conceptos activos
    active_concepts = [k.replace('ont_', '').replace('_', ' ') 
                      for k, v in ont_features_dict.items() 
                      if v > 0 and 'domain' not in k.lower()]
    
    prompt = f"""Analiza el sentimiento del siguiente post de Reddit sobre Inteligencia Artificial.

POST: "{post}"

CONCEPTOS DETECTADOS: {', '.join(active_concepts) if active_concepts else 'Ninguno'}

Clasifica el sentimiento como: negativo, neutro o positivo.
Responde solo con una palabra: negativo, neutro o positivo.
"""
    return prompt

# Ejemplo de uso
sample = df_test.iloc[0]
ont_dict = {col: sample[col] for col in ont_cols}

prompt = create_enriched_prompt(sample['texto_limpio'], ont_dict)

response = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": prompt}]
)

prediction = response.choices[0].message.content.lower()
print(f"Predicción: {prediction}")
print(f"Real: {['negativo', 'neutro', 'positivo'][sample['label']]}")
```

#### 7. RAG (Retrieval-Augmented Generation) con Ontología

```python
from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.document_loaders import DataFrameLoader

# Crear documentos enriquecidos
def create_enriched_documents(df, ont_cols):
    docs = []
    for _, row in df.iterrows():
        # Metadata con features ontológicas top
        ont_summary = {col: row[col] for col in ont_cols if row[col] > 0}
        
        doc_text = f"{row['texto_limpio']}\n\nConceptos: {ont_summary}"
        docs.append({
            'text': doc_text,
            'metadata': {
                'id': row['id'],
                'label': row['label'],
                'ont_concepts': list(ont_summary.keys())
            }
        })
    return docs

# Crear vectorstore
embeddings = HuggingFaceEmbeddings(model_name='sentence-transformers/paraphrase-multilingual-mpnet-base-v2')
docs = create_enriched_documents(df_train, ont_cols)

vectorstore = FAISS.from_texts(
    [d['text'] for d in docs],
    embeddings,
    metadatas=[d['metadata'] for d in docs]
)

# Búsqueda semántica con filtro por conceptos
query = "¿La IA puede ser peligrosa?"
results = vectorstore.similarity_search(query, k=5)

for doc in results:
    print(f"Post: {doc.page_content[:100]}...")
    print(f"Conceptos: {doc.metadata['ont_concepts']}")
    print(f"Sentimiento: {doc.metadata['label']}")
    print("-" * 80)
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

### 1. ✅ Uso de Splits Pre-definidos

**SIEMPRE usa los splits pre-definidos** en la columna `split`:

```python
# ✅ CORRECTO
df_train = df[df['split'] == 'train']  # 968 posts (60%)
df_val = df[df['split'] == 'val']      # 323 posts (20%)
df_test = df[df['split'] == 'test']    # 323 posts (20%)

# ❌ INCORRECTO: Crear tus propios splits
from sklearn.model_selection import train_test_split
train, test = train_test_split(df, test_size=0.2)  # NO HACER ESTO
```

**Razón:** Los splits fueron creados con estratificación por:
- Distribución de labels (negativo/neutro/positivo)
- Distribución de subreddits
- Balance temporal
- **Específicos para gold** (NO reutilizar splits de silver)

Crear nuevos splits introduce:
- Data leakage
- Distribuciones desbalanceadas
- Resultados no comparables con baseline validado

### 2. ⚠️ Columna de Texto Correcta

**CRÍTICO:** Usa `texto_limpio` NO `texto_completo`

```python
# ✅ CORRECTO
X_train_text = df_train['texto_limpio'].values

# ❌ INCORRECTO
X_train_text = df_train['texto_completo'].values  # Columna incorrecta
```

**Razón:** 
- `texto_limpio`: Texto preprocesado (lowercase, sin URLs, etc.)
- `texto_completo`: Texto raw sin procesar
- Usar `texto_completo` reduce performance ~5-10%

### 3. 🚫 NO Normalizar Features Ontológicas

**NO normalizar features ontológicas con StandardScaler**

```python
# ✅ CORRECTO: Usar valores crudos
ont_cols = [c for c in df.columns if c.startswith('ont_')]
X_train_ont = df_train[ont_cols].values
X_test_ont = df_test[ont_cols].values

# Combinar directamente con TF-IDF
X_train = hstack([X_train_tfidf, X_train_ont])

# ❌ INCORRECTO: Normalizar ontología
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
X_train_ont = scaler.fit_transform(X_train_ont)  # DESTRUYE SEMÁNTICA
```

**Razón demostrada empíricamente:**
- Features ontológicas son frecuencias naturales de conceptos
- StandardScaler destruye relaciones semánticas entre conceptos
- **Impacto medido**: -46% en F1-macro al normalizar
- Baseline: 0.3075 → 0.4501 SIN normalizar vs ~0.26 CON normalizar

**Excepción:** 
Para modelos de Deep Learning (LSTM, Transformers) sí puede ser útil normalizar las features ontológicas antes de concatenarlas con embeddings, pero NO uses StandardScaler estándar. Normaliza manualmente:

```python
# Para DL: normalización suave (preserva zeros)
X_train_ont_normalized = X_train_ont / (X_train_ont.max(axis=0) + 1e-8)
```

### 4. 📦 Esquema Híbrido (NO Eliminar Posts sin Ontología)

El dataset incluye 125 posts (7.74%) sin features ontológicas (`ont_*=0`). **NO eliminarlos**.

```python
# ✅ CORRECTO: Usar todos los posts
df_train = df[df['split'] == 'train']  # 968 posts (incluye fallback)

# ❌ INCORRECTO: Eliminar posts sin ontología
df_train = df[(df['split'] == 'train') & (df[ont_cols].sum(axis=1) > 0)]
```

**Razón:**
- El modelo aprende patrones de ambos grupos (TF-IDF puro + TF-IDF+ontología)
- Posts sin ontología aportan información (ausencia de conceptos es informativa)
- **Mejora validada**: +46.35% con esquema híbrido completo
- Eliminar posts reduce dataset de 1,614 → 1,489 (-8%)

### 5. ✔️ Validación de Features Ontológicas

Antes de entrenar, verifica integridad de features:

```python
# 1. Verificar presencia de features
ont_cols = [c for c in df.columns if c.startswith('ont_')]
print(f"Features ontológicas: {len(ont_cols)}")  # Debe ser 37

# 2. Verificar cobertura
posts_with_ont = (df[ont_cols].sum(axis=1) > 0).sum()
coverage = posts_with_ont / len(df) * 100
print(f"Cobertura: {coverage:.2f}%")  # Debe ser ~92.26%

# 3. Verificar valores (no todas cero)
assert df[ont_cols].sum().sum() > 0, "ERROR: Features ontológicas vacías"

# 4. Ver distribución
print(df[ont_cols].describe())
```

### 6. ⚖️ Class Imbalance

El dataset tiene desbalance natural:
- **Positivo**: 811 posts (50.2%)
- **Neutro**: 561 posts (34.8%)
- **Negativo**: 242 posts (15.0%)

**Estrategias validadas:**

```python
# sklearn: class_weight='balanced'
model = LogisticRegression(
    max_iter=1000,
    class_weight='balanced',  # Maneja desbalance automáticamente
    random_state=42
)

# PyTorch: WeightedRandomSampler
from torch.utils.data import WeightedRandomSampler
class_counts = np.bincount(df_train['label'])
weights = 1.0 / class_counts
sample_weights = weights[df_train['label'].values]
sampler = WeightedRandomSampler(sample_weights, len(df_train))

train_loader = DataLoader(train_dataset, batch_size=32, sampler=sampler)

# TensorFlow/Keras: class_weight dict
class_weights = {
    0: len(df_train) / (3 * (df_train['label'] == 0).sum()),  # negativo
    1: len(df_train) / (3 * (df_train['label'] == 1).sum()),  # neutro
    2: len(df_train) / (3 * (df_train['label'] == 2).sum())   # positivo
}
model.fit(X_train, y_train, class_weight=class_weights)
```

### 7. 📊 Evaluación

**Métricas obligatorias:**
- **F1-macro** (da igual peso a todas las clases, detecta problemas con minoritarias)
- **Precision/Recall por clase** (identifica qué clases fallan)
- **Matriz de confusión** (patrones de error)

**Métricas NO recomendadas:**
- Accuracy (oculta problemas con clase minoritaria "negativo")

```python
from sklearn.metrics import classification_report, confusion_matrix, f1_score

# F1-macro (métrica principal)
f1_macro = f1_score(y_test, y_pred, average='macro')
print(f"F1-macro: {f1_macro:.4f}")

# Reporte completo por clase
print(classification_report(y_test, y_pred, 
                          target_names=['Negativo', 'Neutro', 'Positivo']))

# Matriz de confusión
cm = confusion_matrix(y_test, y_pred)
import seaborn as sns
sns.heatmap(cm, annot=True, fmt='d', 
           xticklabels=['Neg', 'Neu', 'Pos'],
           yticklabels=['Neg', 'Neu', 'Pos'])
```

**Baseline de comparación:**
- F1-macro baseline (solo TF-IDF): 0.3075
- F1-macro enriched (TF-IDF + ontología): 0.4501
- **Objetivo mínimo**: F1-macro > 0.40 para considerar mejora significativa

### 8. 🔍 Inspeccionar Posts Fallback

```python
# Posts sin ontología
df_fallback = df[df[ont_cols].sum(axis=1) == 0]
print(f"Posts fallback: {len(df_fallback)} ({100*len(df_fallback)/len(df):.2f}%)")
print(df_fallback[['texto_limpio', 'label']].sample(5))

# Ver ejemplos
for _, row in df_fallback.head(3).iterrows():
    print(f"Texto: {row['texto_limpio'][:100]}...")
    print(f"Label: {['negativo', 'neutro', 'positivo'][row['label']]}")
    print("-" * 80)
```

---

## 🔧 Troubleshooting

### Problema 1: "Usando texto_completo en lugar de texto_limpio"

**Síntoma**: Performance ~5-10% inferior al esperado

**Causa**: Estás usando `texto_completo` (raw) en lugar de `texto_limpio` (preprocesado)

**Solución**:
```python
# ❌ INCORRECTO
X_train_text = df_train['texto_completo'].values

# ✅ CORRECTO
X_train_text = df_train['texto_limpio'].values

# Verificar que estás usando la correcta
print("Columna texto_limpio:")
print(df['texto_limpio'].iloc[0][:100])
print("\nColumna texto_completo:")
print(df['texto_completo'].iloc[0][:100])
```

### Problema 2: "Normalicé ontología y performance cayó"

**Síntoma**: F1-macro cayó drásticamente después de aplicar StandardScaler

**Causa**: StandardScaler destruye semántica de features ontológicas

**Solución**:
```python
# ❌ INCORRECTO: Normalizar ontología
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
X_train_ont = scaler.fit_transform(X_train_ont)  # DESTRUYE SEMÁNTICA

# ✅ CORRECTO: Usar valores crudos
ont_cols = [c for c in df.columns if c.startswith('ont_')]
X_train_ont = df_train[ont_cols].values  # Sin normalización

# Combinar directamente con TF-IDF
X_train = hstack([X_train_tfidf, X_train_ont])

# Resultado esperado: F1-macro ~0.45 (vs ~0.26 normalizado)
```

**Demostración empírica:**
- Sin normalizar: F1-macro = 0.4501 (+46.35% vs baseline)
- Con StandardScaler: F1-macro = 0.26 (-15% vs baseline)
- **Impacto**: -46% en performance

### Problema 3: "Cobertura parece incorrecta"

**Síntoma**: Calculas cobertura y obtienes valores incorrectos

**Causa**: Estás usando métrica incorrecta

**Solución**:
```python
# ❌ INCORRECTO: Solo cuenta un concepto específico
coverage_wrong = (df['ont_InteligenciaArtificial_Positivo'] > 0).mean()

# ✅ CORRECTO: Cuenta cualquier feature ontológica
ont_cols = [c for c in df.columns if c.startswith('ont_')]
coverage_correct = (df[ont_cols].sum(axis=1) > 0).mean()
print(f"Cobertura: {100*coverage_correct:.2f}%")  # Debe ser ~92.26%

# Verificar
posts_with_ont = (df[ont_cols].sum(axis=1) > 0).sum()
print(f"Posts con ontología: {posts_with_ont}/{ len(df)}")  # 1,489/1,614
```

### Problema 4: "Eliminé posts sin ontología y performance cayó"

**Síntoma**: Eliminaste los 125 posts con `ont_*=0` y el modelo empeoró

**Causa**: Posts sin ontología aportan información (esquema híbrido)

**Solución**:
```python
# ❌ INCORRECTO: Eliminar posts sin ontología
df_train = df[(df['split'] == 'train') & (df[ont_cols].sum(axis=1) > 0)]

# ✅ CORRECTO: Mantener todos los posts
df_train = df[df['split'] == 'train']  # 968 posts (incluye 75 fallback)

# Razón: Modelo aprende de ambos grupos
# - Posts CON ontología: TF-IDF + ont_* > 0
# - Posts SIN ontología: TF-IDF + ont_* = 0 (fallback)
# Mejora validada: +46.35% con esquema híbrido completo
```

### Problema 5: "Creé mis propios splits y resultados no reproducen"

**Síntoma**: F1-macro distinto al reportado (~0.45)

**Causa**: Creaste splits nuevos en lugar de usar los pre-definidos

**Solución**:
```python
# ❌ INCORRECTO: Crear splits custom
from sklearn.model_selection import train_test_split
train, test = train_test_split(df, test_size=0.2)

# ✅ CORRECTO: Usar splits pre-definidos
df_train = df[df['split'] == 'train']  # 968 posts (60%)
df_val = df[df['split'] == 'val']      # 323 posts (20%)
df_test = df[df['split'] == 'test']    # 323 posts (20%)

# Verificar tamaños
print(f"Train: {len(df_train)}, Val: {len(df_val)}, Test: {len(df_test)}")
# Output: Train: 968, Val: 323, Test: 323
```

### Problema 6: "Hay NaN en features ontológicas"

**Síntoma**: `df[ont_cols].isna().sum()` muestra valores

**Causa**: No debería haber NaN en dataset validado

**Solución**:
```python
# Verificar
ont_cols = [c for c in df.columns if c.startswith('ont_')]
nan_count = df[ont_cols].isna().sum().sum()
print(f"NaN count: {nan_count}")  # Debe ser 0

# Si hay NaN (no debería), aplicar fallback manual
if nan_count > 0:
    print("WARNING: NaN detectados en features ontológicas")
    df[ont_cols] = df[ont_cols].fillna(0.0)
    
# Re-verificar
assert df[ont_cols].isna().sum().sum() == 0, "Todavía hay NaN"
```

### Problema 7: "Modelo no mejora con ontología"

**Síntoma**: F1-macro similar con/sin features `ont_*`

**Diagnóstico**:
```python
# 1. Verificar cobertura en tu split
ont_cols = [c for c in df.columns if c.startswith('ont_')]
train = df[df['split'] == 'train']
train_coverage = (train[ont_cols].sum(axis=1) > 0).mean()
print(f"Cobertura train: {100*train_coverage:.2f}%")  # ~92.26%

# 2. Verificar varianza de features (no todas cero)
print(train[ont_cols].var().sort_values(ascending=False).head(10))

# 3. Verificar que NO normalizaste
print(train[ont_cols].describe())
# Valores deben estar en rango 0-5, NO en -1 a 1 (normalizado)

# 4. Verificar importancia
from sklearn.ensemble import RandomForestClassifier
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(train[ont_cols], train['label'])
importances = pd.DataFrame({
    'feature': ont_cols,
    'importance': rf.feature_importances_
}).sort_values('importance', ascending=False)
print(importances.head(10))
```

**Soluciones**:
- ✅ NO normalizar features ontológicas
- ✅ Usar `class_weight='balanced'` (desbalance de clases)
- ✅ Combinar TF-IDF + ontología (no solo ontología)
- ✅ Verificar que usas `texto_limpio` no `texto_completo`
- ✅ Verificar splits pre-definidos (no custom)

### Problema 8: "No entiendo los valores de las features"

**Síntoma**: Valores como `ont_InteligenciaArtificial_Positivo=3.0` confusos

**Explicación**:
```python
# Valores = frecuencia de menciones de conceptos con polaridad
# Ejemplo:
texto = "AI is great! Machine learning improves AI. AI is the future."
# Conceptos detectados:
# - "AI" (3 veces) → InteligenciaArtificial
# - "Machine learning" (1 vez) → AprendizajeAutomatico
# - "great", "improves", "future" → Polaridad Positiva

# Resultado:
# ont_InteligenciaArtificial_Positivo = 3.0 (3 menciones)
# ont_AprendizajeAutomatico_Neutro = 1.0 (1 mención)

# Valor 0 = concepto NO presente
# Valor > 0 = frecuencia normalizada (rango típico: 0.1 - 5.0)
```

**Verificación**:
```python
# Ver distribución de valores
print(df[ont_cols].describe())

# Posts con valores altos
sample = df[df['ont_InteligenciaArtificial_Positivo'] > 2.0].iloc[0]
print(f"Texto: {sample['texto_limpio'][:150]}...")
print(f"ont_InteligenciaArtificial_Positivo: {sample['ont_InteligenciaArtificial_Positivo']:.2f}")
print(f"Label: {['negativo', 'neutro', 'positivo'][sample['label']]}")
```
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

### Notebooks de Validación

- **Generación dataset**: `notebooks/ENR_GLD_enrichment_01.ipynb`
  - Genera `data/gold/gold_enriched_ontology.parquet` (3.19 MB)
  - 37 features ontológicas (v05)
  - 1,614 posts (92.26% cobertura)
  
- **Validación baseline vs enriched**: `notebooks/BSL_ML_gld_tfidf_lr_01.ipynb` ✅
  - **Resultado validado**: +46.35% mejora (F1-macro: 0.3075 → 0.4501)
  - Compara TF-IDF solo vs TF-IDF + ontología
  - Verificado: NO normalizar features ontológicas
  
- **Validación ontología**: `notebooks/ENR_GLD_enrichment_validation_01.ipynb`
  - Análisis de cobertura (92.26%)
  - Quality checks

### Dataset y Archivos

- **Dataset principal**: `data/gold/gold_enriched_ontology.parquet`
  - Size: 3.19 MB
  - Posts: 1,614 (100% preservados)
  - Columns: 127 (90 baseline + 37 ontológicas)
  - Cobertura: 92.26% (1,489/1,614)
  - Splits: train=968, val=323, test=323

- **Ontología**: `data/gold/ontology/` (versión v04)
  - `rr-core.ttl` - Clases base
  - `rr-sentiment.ttl` - Emociones y polaridad
  - `rr-domain.ttl` - Dominios específicos
  - `rr-shapes.ttl` - Validación SHACL

### Documentación Técnica

- **Guía de ontología**: `Documents/Technical/DOCUMENTACION_ONTOLOGIA_v04.md`
- **Guía de dataset (este documento)**: `Documents/Technical/GUIA_USO_DATASET_GOLD_v05.md`

### Scripts

- **Enriquecimiento**: `src/ontology/enricher.py`
- **Extracción**: `src/ontology/extractor.py`

---

## 🔄 Historial de Versiones

| Versión | Fecha | Cambios |
|---------|-------|---------|
| **v05 (actual)** | 2025-11-11 | ✅ Esquema híbrido validado<br>✅ 100% preservación de datos (1,614 posts)<br>✅ 92.26% cobertura ontológica (1,489 posts)<br>✅ 37 features `ont_*` (filtradas de 81)<br>✅ Sin NaN en columnas ontológicas<br>✅ **+46.35% mejora validada** (F1-macro: 0.4501)<br>✅ Splits específicos para gold (NO silver) |
| **v04** | 2025-11-10 | Ontología modular OWL/SKOS<br>Solo posts con ontología (420/1,614)<br>26% cobertura efectiva |
| **v01-v03** | 2025-11-09 | Versiones experimentales<br>Solo concepto InteligenciaArtificial<br>14% cobertura |

### Cambios Importantes en v05

**Mejoras Validadas:**
- ✅ Splits correctos para gold (antes usaba splits de silver)
- ✅ Confirmado: NO normalizar ontología (StandardScaler destruye semántica)
- ✅ Columna correcta: `texto_limpio` (NO `texto_completo`)
- ✅ Esquema híbrido: Incluir posts sin ontología mejora performance
- ✅ Baseline validado: F1-macro 0.3075 (solo TF-IDF)
- ✅ Enriched validado: F1-macro 0.4501 (TF-IDF + ontología)
- ✅ **Mejora neta: +46.35%** (superó objetivo +10.82%)

**Notebook renombrado:**
- `BSL_ML_gld_tfidf_lr_ENRICHED_TEST.ipynb` → `BSL_ML_gld_tfidf_lr_01.ipynb` (validado)
- Notebook original movido a `Deprecated/`

---

## 📧 Soporte

Para preguntas, issues o contribuciones, consulta:
- **Quick Start**: Ver sección "🚀 Quick Start" al inicio del documento
- **Notebooks validados**: `notebooks/BSL_ML_gld_tfidf_lr_01.ipynb`
- **Documentación técnica**: `Documents/Technical/`
- **Scripts**: `src/ontology/`

**Última actualización**: 2025-11-11  
**Versión dataset**: v05 (gold_enriched_ontology.parquet)  
**Mejora validada**: +46.35% F1-macro  
**Cobertura ontológica**: 92.26% (1,489/1,614)
