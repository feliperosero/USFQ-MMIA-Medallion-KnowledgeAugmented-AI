# 📦 Artifacts Directory - Nueva Estructura

**Fecha de implementación:** 3 de Noviembre, 2025
**Nomenclatura:** Estándar jerárquico BSL/ENR

---

## 🏗️ Estructura Jerárquica

Este directorio usa una **estructura jerárquica** (Opción A) que organiza artifacts por:
1. **Enfoque** (BSL, ENR, CMP, SHARED, EXPERIMENTAL)
2. **Categoría** (models, vectorizers, metrics, etc.)

```
artifacts/
├── BSL/                          # Baseline (sin ontología)
│   ├── models/                   # Modelos ML/DL baseline
│   ├── vectorizers/              # TF-IDF, Word2Vec baseline
│   ├── metrics/                  # Métricas de baseline
│   ├── configs/                  # Configuraciones baseline
│   ├── splits/                   # Splits train/val/test
│   ├── data/                     # Léxicos, vocabularios
│   └── viz/                      # Visualizaciones
│
├── ENR/                          # Enriched (con ontología)
│   ├── models/                   # Modelos enriquecidos
│   ├── vectorizers/              # Vectorizadores enriquecidos
│   ├── feature_engineering/      # Extractores ontológicos
│   ├── pipelines/                # Pipelines completos
│   ├── metrics/                  # Métricas enriquecidas
│   ├── configs/                  # Configuraciones enriquecidas
│   ├── splits/                   # Splits enriquecidos
│   ├── data/                     # Datos ontológicos
│   └── viz/                      # Visualizaciones ontológicas
│
├── CMP/                          # Comparaciones BSL vs ENR
│   ├── metrics/                  # Métricas comparativas
│   └── viz/                      # Gráficos comparativos
│
├── SHARED/                       # Artifacts compartidos
│   ├── configs/                  # Configs generales (label_map, etc.)
│   └── splits/                   # Splits comunes
│
├── EXPERIMENTAL/                 # Pruebas temporales
│   └── (subdirectorios variables)
│
└── [artifacts antiguos]          # ⚠️ Artifacts legacy (mantener sin cambios)
    ├── model_lr_enriched.joblib
    ├── metrics_baseline.json
    └── ...
```

---

## 📋 Nomenclatura Estándar

### Formato

```
{ENFOQUE}_{CATEGORIA}_{LAYER}_{NOMBRE}_{VERSION}.{EXT}
```

**Ejemplo completo:**
```
ENR_model_gld_tfidf_lr_v01.joblib
│   │     │   │        │   └─ Extensión (.joblib, .json, .csv, etc.)
│   │     │   │        └───── Versión (v01, v02, ...)
│   │     │   └────────────── Nombre descriptor (snake_case)
│   │     └────────────────── Layer: slv (silver), gld (gold)
│   └──────────────────────── Categoría: model, vec, fe, pipeline, metric, config, split, data, viz
└──────────────────────────── Enfoque: BSL, ENR, CMP, GEN, SUM, EXP
```

### Prefijos de Enfoque

| Prefijo | Descripción | Ejemplo |
|---------|-------------|---------|
| **BSL** | Baseline (sin ontología) | `BSL_model_gld_tfidf_lr_v01.joblib` |
| **ENR** | Enriched (con ontología) | `ENR_model_gld_tfidf_lr_v01.joblib` |
| **CMP** | Comparison (BSL vs ENR) | `CMP_metric_gld_bsl_vs_enr_v01.json` |
| **GEN** | Generic (compartido) | `GEN_config_gld_label_map_v01.json` |
| **SUM** | Summary (resúmenes) | `SUM_data_gld_executive_summary_v01.json` |
| **EXP** | Experimental (pruebas) | `EXP_model_gld_test_bert_v01.pt` |

---

## 🚀 Uso en Notebooks y Scripts

### Importar módulo de utilidades

```python
from src.utils.artifact_paths import (
    get_baseline_manager,
    get_enriched_manager,
    get_comparison_manager,
    get_shared_manager
)
```

### Ejemplo: Baseline (BSL)

```python
import joblib
import json

# Crear manager para artifacts baseline
apm = get_baseline_manager(layer="gld", version="v01")

# Generar paths
model_path = apm.model("tfidf_lr")           # BSL_model_gld_tfidf_lr_v01.joblib
vec_path = apm.vectorizer("tfidf")           # BSL_vec_gld_tfidf_v01.joblib
metric_path = apm.metric("performance")      # BSL_metric_gld_performance_v01.json
config_path = apm.config("label_map")        # BSL_config_gld_label_map_v01.json
split_path = apm.split("train_val_test")     # BSL_split_gld_train_val_test_v01.joblib
data_path = apm.data("lexicon_ir", ext="csv") # BSL_data_gld_lexicon_ir_v01.csv

# Guardar artifacts
joblib.dump(model, model_path)
joblib.dump(vectorizer, vec_path)
with open(metric_path, 'w') as f:
    json.dump(metrics, f, indent=2)

# Paths se crean automáticamente:
# artifacts/BSL/models/BSL_model_gld_tfidf_lr_v01.joblib
# artifacts/BSL/vectorizers/BSL_vec_gld_tfidf_v01.joblib
# artifacts/BSL/metrics/BSL_metric_gld_performance_v01.json
```

### Ejemplo: Enriched (ENR)

```python
# Crear manager para artifacts enriquecidos
apm_enr = get_enriched_manager(layer="gld", version="v01")

# Generar paths
model_path = apm_enr.model("tfidf_lr")                              # ENR_model_gld_tfidf_lr_v01.joblib
pipeline_path = apm_enr.pipeline("tfidf_lr")                        # ENR_pipeline_gld_tfidf_lr_v01.joblib
fe_path = apm_enr.feature_extractor("ontology_extractor")           # ENR_fe_gld_ontology_extractor_v01.joblib
vec_path = apm_enr.vectorizer("tfidf")                              # ENR_vec_gld_tfidf_v01.joblib
metric_path = apm_enr.metric("performance")                         # ENR_metric_gld_performance_v01.json
data_path = apm_enr.data("ontology_coverage")                       # ENR_data_gld_ontology_coverage_v01.json

# Guardar artifacts
joblib.dump(model, model_path)
joblib.dump(pipeline, pipeline_path)
joblib.dump(feature_extractor, fe_path)

# Paths se crean automáticamente:
# artifacts/ENR/models/ENR_model_gld_tfidf_lr_v01.joblib
# artifacts/ENR/pipelines/ENR_pipeline_gld_tfidf_lr_v01.joblib
# artifacts/ENR/feature_engineering/ENR_fe_gld_ontology_extractor_v01.joblib
```

### Ejemplo: Comparaciones (CMP)

```python
# Crear manager para comparaciones
apm_cmp = get_comparison_manager(layer="gld", version="v01")

# Generar paths
comparison_path = apm_cmp.metric("bsl_vs_enr")          # CMP_metric_gld_bsl_vs_enr_v01.json
diagnosis_path = apm_cmp.metric("diagnosis")            # CMP_metric_gld_diagnosis_v01.json
viz_path = apm_cmp.viz("performance_comparison")        # CMP_viz_gld_performance_comparison_v01.png

# Guardar comparación
with open(comparison_path, 'w') as f:
    json.dump(comparison_data, f, indent=2)

# Paths se crean automáticamente:
# artifacts/CMP/metrics/CMP_metric_gld_bsl_vs_enr_v01.json
# artifacts/CMP/viz/CMP_viz_gld_performance_comparison_v01.png
```

### Ejemplo: Shared/Generic (GEN)

```python
# Crear manager para artifacts compartidos
apm_gen = get_shared_manager(layer="gld", version="v01")

# Generar paths (usados por BSL y ENR)
label_map_path = apm_gen.config("label_map")            # GEN_config_gld_label_map_v01.json
test_idx_path = apm_gen.split("test_idx", ext="npy")    # GEN_split_gld_test_idx_v01.npy

# Guardar configs compartidos
with open(label_map_path, 'w') as f:
    json.dump(label_map, f, indent=2)

# Paths se crean automáticamente:
# artifacts/SHARED/configs/GEN_config_gld_label_map_v01.json
# artifacts/SHARED/splits/GEN_split_gld_test_idx_v01.npy
```

---

## 📊 Categorías de Artifacts

### 1. **models/** - Modelos ML/DL

```python
# Baseline
apm.model("tfidf_lr")                   # BSL_model_gld_tfidf_lr_v01.joblib
apm.model("svm")                        # BSL_model_gld_svm_v01.joblib
apm.model("xlm_roberta", ext="pt")      # BSL_model_gld_xlm_roberta_v01.pt

# Enriched
apm_enr.model("tfidf_lr")               # ENR_model_gld_tfidf_lr_v01.joblib
apm_enr.model("ensemble")               # ENR_model_gld_ensemble_v01.joblib
```

### 2. **vectorizers/** - Vectorizadores

```python
apm.vectorizer("tfidf")                 # BSL_vec_gld_tfidf_v01.joblib
apm.vectorizer("word2vec")              # BSL_vec_gld_word2vec_v01.joblib
apm_enr.vectorizer("tfidf")             # ENR_vec_gld_tfidf_v01.joblib
```

### 3. **feature_engineering/** - Extractores (solo ENR)

```python
apm_enr.feature_extractor("ontology_extractor")     # ENR_fe_gld_ontology_extractor_v01.joblib
apm_enr.feature_extractor("semantic_features")      # ENR_fe_gld_semantic_features_v01.joblib
```

### 4. **pipelines/** - Pipelines completos (principalmente ENR)

```python
apm_enr.pipeline("tfidf_lr")            # ENR_pipeline_gld_tfidf_lr_v01.joblib
apm_enr.pipeline("ensemble")            # ENR_pipeline_gld_ensemble_v01.joblib
```

### 5. **metrics/** - Métricas y evaluaciones

```python
# Baseline
apm.metric("performance")               # BSL_metric_gld_performance_v01.json
apm.metric("cross_validation")          # BSL_metric_gld_cross_validation_v01.json

# Enriched
apm_enr.metric("performance")           # ENR_metric_gld_performance_v01.json
apm_enr.metric("improvements")          # ENR_metric_gld_improvements_v01.json

# Comparaciones
apm_cmp.metric("bsl_vs_enr")            # CMP_metric_gld_bsl_vs_enr_v01.json
apm_cmp.metric("diagnosis")             # CMP_metric_gld_diagnosis_v01.json
```

### 6. **configs/** - Configuraciones y metadatos

```python
apm.config("label_map")                 # BSL_config_gld_label_map_v01.json
apm.config("class_weights")             # BSL_config_gld_class_weights_v01.json
apm_enr.config("metadata")              # ENR_config_gld_metadata_v01.json
apm_enr.config("features_active")       # ENR_config_gld_features_active_v01.json
apm_gen.config("label_map")             # GEN_config_gld_label_map_v01.json (compartido)
```

### 7. **splits/** - Índices de splits

```python
apm.split("train_val_test")             # BSL_split_gld_train_val_test_v01.joblib
apm.split("test_idx", ext="npy")        # BSL_split_gld_test_idx_v01.npy
apm_enr.split("train_val_test")         # ENR_split_gld_train_val_test_v01.joblib
```

### 8. **data/** - Datasets, léxicos, vocabularios

```python
apm.data("lexicon_ir", ext="csv")       # BSL_data_gld_lexicon_ir_v01.csv
apm.data("lexicon_ir", ext="json")      # BSL_data_gld_lexicon_ir_v01.json
apm_enr.data("ontology_coverage")       # ENR_data_gld_ontology_coverage_v01.json
apm_enr.data("improvement_recs")        # ENR_data_gld_improvement_recs_v01.json
```

### 9. **viz/** - Visualizaciones

```python
apm.viz("confusion_matrix")             # BSL_viz_gld_confusion_matrix_v01.png
apm.viz("training_curves")              # BSL_viz_gld_training_curves_v01.png
apm_enr.viz("feature_importance")       # ENR_viz_gld_feature_importance_v01.png
apm_enr.viz("ontology_hierarchy")       # ENR_viz_gld_ontology_hierarchy_v01.png
apm_cmp.viz("performance_comparison")   # CMP_viz_gld_performance_comparison_v01.png
```

---

## 🔄 Versionamiento

### Incrementar versión cuando:
- ✅ Cambian hiperparámetros del modelo
- ✅ Se modifica el dataset de entrenamiento
- ✅ Se agregan/eliminan features
- ✅ Cambia la arquitectura del modelo

### NO incrementar versión cuando:
- ❌ Solo cambias el nombre del archivo
- ❌ Mueves el archivo a otro directorio
- ❌ Actualizas documentación

### Ejemplo de evolución:

```python
# Versión inicial
apm.model("tfidf_lr")  # BSL_model_gld_tfidf_lr_v01.joblib

# Optimizas hiperparámetros
apm_v02 = get_baseline_manager(layer="gld", version="v02")
apm_v02.model("tfidf_lr")  # BSL_model_gld_tfidf_lr_v02.joblib

# Cambias a SVM (nombre diferente, version vuelve a v01)
apm.model("svm")  # BSL_model_gld_svm_v01.joblib
```

---

## 📝 Convenciones

### DO ✅

1. Usar prefijos BSL/ENR/CMP/GEN consistentemente
2. Incluir versión en todos los artifacts (`_v01`, `_v02`)
3. Usar nombres descriptivos en snake_case
4. Documentar cada artifact significativo
5. Usar `get_*_manager()` para generar paths automáticamente

### DON'T ❌

1. No usar nombres ambiguos (`model.joblib`, `data.csv`)
2. No omitir el layer (`slv` o `gld`)
3. No usar guiones (`-`) - usar guiones bajos (`_`)
4. No mezclar camelCase y snake_case
5. No versionar con fechas (`_20241103`) - usar `_v01`
6. No crear artifacts sin documentar

---

## 🗂️ Artifacts Legacy (Mantener sin cambios)

Los artifacts **antiguos** se mantienen en el directorio raíz de `artifacts/` sin cambios:

```
artifacts/
├── model_lr_enriched.joblib                    # ⚠️ Legacy - mantener
├── metrics_baseline.json                       # ⚠️ Legacy - mantener
├── enriched_vs_baseline_comparison.json        # ⚠️ Legacy - mantener
└── ...
```

**⚠️ NO RENOMBRAR NI MOVER** estos artifacts. Los notebooks existentes dependen de ellos.

**Para nuevos artifacts:** Usar la nueva nomenclatura y estructura jerárquica.

---

## 🔍 Buscar Artifacts

### Por enfoque:

```bash
# Todos los artifacts baseline
ls artifacts/BSL/**/*

# Todos los artifacts enriquecidos
ls artifacts/ENR/**/*

# Todas las comparaciones
ls artifacts/CMP/**/*
```

### Por categoría:

```bash
# Todos los modelos
ls artifacts/*/models/*

# Todas las métricas
ls artifacts/*/metrics/*

# Todas las visualizaciones
ls artifacts/*/viz/*
```

### Por versión:

```bash
# Todos los v01
find artifacts -name "*_v01.*"

# Todos los v02
find artifacts -name "*_v02.*"
```

---

## 📚 Referencias

- **Propuesta completa:** [`NOMENCLATURA_ARTIFACTS_PROPUESTA.md`](../NOMENCLATURA_ARTIFACTS_PROPUESTA.md)
- **Script de migración:** `scripts/migrate_artifacts.py` (cuando esté disponible)
- **Módulo de utilidades:** [`src/utils/artifact_paths.py`](../src/utils/artifact_paths.py)
- **README principal:** [`README.md`](../README.md) - Sección "📦 Nomenclatura de Artifacts"

---

**Fecha de creación:** 3 de Noviembre, 2025
**Última actualización:** 3 de Noviembre, 2025
**Autor:** Felipe Rosero - Tesis USFQ
