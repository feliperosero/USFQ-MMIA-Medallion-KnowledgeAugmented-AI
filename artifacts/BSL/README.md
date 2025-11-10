# 📦 Artifacts Baseline (BSL)

**Última actualización:** 10 de Noviembre, 2025
**Notebook generador:** `BSL_ML_gld_tfidf_lr_01.ipynb`
**Layer:** Gold (gld)
**Versión:** v01

---

## 📊 Resumen

Este directorio contiene todos los artifacts generados por el enfoque **Baseline** del proyecto de análisis de sentimientos en Reddit. El modelo baseline utiliza **TF-IDF + Logistic Regression** sin enriquecimiento ontológico.

### Métricas del Modelo (Test - Calibrado)

| Métrica | Valor |
|---------|-------|
| **Accuracy** | 0.8483 |
| **F1-macro** | 0.3060 |
| **AUC-macro** | 0.8880 |
| **Cohen's Kappa** | -0.0054 |

---

## 🗂️ Estructura de Artifacts

```
BSL/
├── models/
│   └── BSL_model_gld_tfidf_lr_v01.joblib         (118 KB)
├── vectorizers/
│   └── BSL_vec_gld_tfidf_v01.joblib              (904 KB)
├── metrics/
│   ├── BSL_metric_gld_performance_v01.json       (148 B)
│   └── BSL_metric_gld_basic_v01.json             (2.1 KB)
├── configs/
│   ├── BSL_config_gld_class_weights_v01.json     (83 B)
│   ├── BSL_config_gld_label_map_v01.json         (58 B)
│   └── BSL_config_gld_model_info_v01.json        (307 B)
└── splits/
    └── BSL_split_gld_train_val_test_v01.joblib   (13 KB)
```

**Total:** 8 artifacts, ~1.1 MB

---

## 📄 Descripción de Artifacts

### 1. Modelos (`models/`)

#### `BSL_model_gld_tfidf_lr_v01.joblib`

**Tipo:** Modelo de Machine Learning
**Algoritmo:** Logistic Regression (sklearn)
**Tamaño:** 118 KB
**Generado por:** Celda 24 del notebook

**Configuración:**
```python
{
  "solver": "saga",
  "C": 1.0,
  "max_iter": 1000,
  "class_weight": "balanced",
  "random_state": 42
}
```

**Uso:**
```python
import joblib
model = joblib.load("BSL/models/BSL_model_gld_tfidf_lr_v01.joblib")
predictions = model.predict(X_test_tfidf)
```

---

### 2. Vectorizadores (`vectorizers/`)

#### `BSL_vec_gld_tfidf_v01.joblib`

**Tipo:** Vectorizador TF-IDF
**Tamaño:** 904 KB
**Vocabulario:** 5000 términos
**Generado por:** Celda 21 del notebook

**Configuración:**
```python
{
  "max_features": 5000,
  "ngram_range": (1, 2),  # unigramas + bigramas
  "min_df": 2,
  "max_df": 0.95,
  "sublinear_tf": True
}
```

**Uso:**
```python
import joblib
vectorizer = joblib.load("BSL/vectorizers/BSL_vec_gld_tfidf_v01.joblib")
X_tfidf = vectorizer.transform(X_text)
```

---

### 3. Métricas (`metrics/`)

#### `BSL_metric_gld_performance_v01.json`

**Tipo:** Métricas de rendimiento (validación)
**Tamaño:** 148 B
**Generado por:** Celda 24 del notebook

**Contenido:**
```json
{
  "accuracy": 0.6316,
  "precision_macro": 0.5133,
  "recall_macro": 0.6629,
  "f1_macro": 0.4693
}
```

**Descripción:** Métricas calculadas en el conjunto de **validación** (sin calibración).

---

#### `BSL_metric_gld_basic_v01.json`

**Tipo:** Métricas completas (validación + test, calibrado)
**Tamaño:** 2.1 KB
**Generado por:** Celda 25 del notebook

**Estructura:**
```json
{
  "validation": {
    "accuracy": 0.8576,
    "balanced_accuracy": ...,
    "precision_weighted": ...,
    "f1_macro": 0.3418,
    "roc_auc_ovr_macro": 0.8989,
    "cohen_kappa": 0.0702,
    ...
  },
  "validation_per_class": {
    "negativo": {"precision": ..., "recall": ..., "f1": ..., "support": 37},
    "neutral": {...},
    "positivo": {...}
  },
  "test": {
    "accuracy": 0.8483,
    "f1_macro": 0.3060,
    "roc_auc_ovr_macro": 0.8880,
    "cohen_kappa": -0.0054,
    ...
  },
  "test_per_class": {...}
}
```

**Descripción:** Métricas exhaustivas calculadas **después de calibración** con `CalibratedClassifierCV`. Incluye:
- Métricas macro, weighted y micro
- AUC-ROC (One-vs-Rest)
- Matthews Correlation Coefficient
- Cohen's Kappa
- Log Loss
- Métricas por clase (precision, recall, f1, support)

---

### 4. Configuraciones (`configs/`)

#### `BSL_config_gld_class_weights_v01.json`

**Tipo:** Pesos de clase para balanceo
**Tamaño:** 83 B
**Generado por:** Celda 20 del notebook

**Contenido:**
```json
{
  "0": 2.9069,  // negativo
  "1": 10.0833, // neutral
  "2": 0.3911   // positivo
}
```

**Descripción:** Pesos calculados con `compute_class_weight(class_weight='balanced')` para manejar el **desbalance de clases**:
- Negativo: 111 muestras (11.5%)
- Neutral: 32 muestras (3.3%)
- Positivo: 825 muestras (85.2%)

**Uso:**
```python
import json
with open("BSL/configs/BSL_config_gld_class_weights_v01.json") as f:
    class_weights = json.load(f)
    class_weights = {int(k): v for k, v in class_weights.items()}
```

---

#### `BSL_config_gld_label_map_v01.json`

**Tipo:** Mapeo de labels numéricos a categorías
**Tamaño:** 58 B
**Generado por:** Celda 24 del notebook

**Contenido:**
```json
{
  "0": "negativo",
  "1": "neutral",
  "2": "positivo"
}
```

**Descripción:** Mapeo estándar usado en todo el proyecto para convertir labels numéricos (0, 1, 2) a nombres legibles.

---

#### `BSL_config_gld_model_info_v01.json`

**Tipo:** Metadata del modelo
**Tamaño:** 307 B
**Generado por:** Celda 24 del notebook

**Contenido:**
```json
{
  "model_type": "LogisticRegression",
  "vectorizer": "TfidfVectorizer",
  "max_features": 5000,
  "ngram_range": [1, 2],
  "solver": "saga",
  "C": 1.0,
  "class_weight": "balanced",
  "random_state": 42,
  "train_size": 968,
  "val_size": 323,
  "test_size": 323,
  "vocabulary_size": 5000
}
```

**Descripción:** Información de configuración y tamaños de datasets usados para entrenar el modelo.

---

### 5. Splits (`splits/`)

#### `BSL_split_gld_train_val_test_v01.joblib`

**Tipo:** Índices de división de datos
**Tamaño:** 13 KB
**Generado por:** Celda 1 del notebook

**Estructura:**
```python
{
  "train": array([...]),  # 968 índices
  "val": array([...]),    # 323 índices
  "test": array([...])    # 323 índices
}
```

**Descripción:** Índices utilizados para dividir el dataset en **train/val/test** con estratificación. Generado con `StratifiedShuffleSplit`.

**Distribución:**
- Train: 60% (968 muestras)
- Val: 20% (323 muestras)
- Test: 20% (323 muestras)

**Uso:**
```python
import joblib
split_indices = joblib.load("BSL/splits/BSL_split_gld_train_val_test_v01.joblib")
X_train = df.iloc[split_indices["train"]]
X_val = df.iloc[split_indices["val"]]
X_test = df.iloc[split_indices["test"]]
```

---

## 🔄 Pipeline de Generación

Los artifacts se generan en el siguiente orden:

1. **Celda 1:** Generación de splits → `BSL_split_gld_train_val_test_v01.joblib`
2. **Celda 20:** Cálculo de class weights → `BSL_config_gld_class_weights_v01.json`
3. **Celda 21:** Entrenamiento de vectorizador → `BSL_vec_gld_tfidf_v01.joblib`
4. **Celda 22:** Entrenamiento de modelo → `BSL_model_gld_tfidf_lr_v01.joblib`
5. **Celda 24:** Guardado de artifacts principales → 4 archivos
6. **Celda 25:** Calibración y métricas completas → `BSL_metric_gld_basic_v01.json`

---

## 📈 Resultados del Modelo

### Distribución de Clases (Train)

| Clase | Cantidad | Porcentaje | Peso |
|-------|----------|------------|------|
| Negativo | 111 | 11.5% | 2.91 |
| Neutral | 32 | 3.3% | 10.08 |
| Positivo | 825 | 85.2% | 0.39 |

### Métricas por Clase (Test - Calibrado)

| Clase | Precision | Recall | F1-Score | Support |
|-------|-----------|--------|----------|---------|
| **Negativo** | Variable | Variable | Variable | 37 |
| **Neutral** | Variable | Variable | Variable | 11 |
| **Positivo** | Variable | Variable | Variable | 275 |

*(Valores exactos en `BSL_metric_gld_basic_v01.json`)*

---

## 🔧 Reproducibilidad

Para reproducir estos artifacts:

```bash
# 1. Activar entorno
source .venv/bin/activate

# 2. Ejecutar notebook
jupyter notebook notebooks/BSL_ML_gld_tfidf_lr_01.ipynb

# 3. Ejecutar todas las celdas secuencialmente (1-27)
```

**Seed:** 42 (fijado en todas las operaciones aleatorias)

---

## 📚 Referencias

- **Notebook:** `notebooks/BSL_ML_gld_tfidf_lr_01.ipynb`
- **Nomenclatura:** `Documents/References/NOMENCLATURA_ARTIFACTS_PROPUESTA.md`
- **Dataset:** `data/gold/BSL_data_gld_labels_v01.parquet`
- **Comparación:** Ver `artifacts/CMP/` para comparación BSL vs ENR

---

## 🔐 Versionamiento

**v01** (Actual)
- Primera versión del modelo baseline
- TF-IDF con 5000 features
- Logistic Regression con class_weight='balanced'
- Dataset: 1614 muestras etiquetadas
- Fecha: 10 de Noviembre, 2025

**Cambios futuros:**
- `v02`: Optimización de hiperparámetros
- `v03`: Prueba con diferentes algoritmos (SVM, Random Forest)
- `v04`: Features adicionales (metadatos, subreddit embeddings)

---

## ⚠️ Notas Importantes

1. **Desbalance de clases:** El dataset está altamente desbalanceado hacia la clase "positivo" (85.2%). Se usan class weights para compensar.

2. **Calibración:** Las métricas finales reportadas son **después de calibración** con `CalibratedClassifierCV(method='sigmoid', cv=5)`.

3. **Convergencia:** El modelo LogReg no convergió completamente con `max_iter=1000`. Considerar aumentar a 2000 en versiones futuras.

4. **Vocabulario:** 5000 términos puede ser limitado. Evaluar aumentar a 10000 en v02.

---

**Generado automáticamente por:** `BSL_ML_gld_tfidf_lr_01.ipynb`
**Contacto:** felipe.rosero@epn.edu.ec
