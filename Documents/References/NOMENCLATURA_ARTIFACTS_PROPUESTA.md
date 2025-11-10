# 📦 Nomenclatura Estándar para Artifacts

**Fecha:** 3 de Noviembre, 2025
**Versión:** 1.0
**Objetivo:** Establecer nomenclatura consistente y escalable para todos los artifacts generados en el proyecto

---

## 🎯 Filosofía de Nomenclatura

### Principios Fundamentales

1. **Consistencia con Notebooks:** Usar prefijos BSL/ENR para alineación directa
2. **Trazabilidad:** Identificar origen (notebook o script Python)
3. **Versionamiento:** Soportar múltiples versiones del mismo artifact
4. **Escalabilidad:** Permitir crecimiento sin colisiones de nombres
5. **Legibilidad:** Nombres autodescriptivos sin consultar documentación

---

## 🏗️ Estructura General

```
{ENFOQUE}_{CATEGORIA}_{LAYER}_{NOMBRE}_{VERSION}.{EXT}
```

### Componentes

| Componente | Descripción | Valores | Ejemplo |
|-----------|-------------|---------|---------|
| **ENFOQUE** | Enfoque experimental | `BSL`, `ENR` | `BSL`, `ENR` |
| **CATEGORIA** | Tipo de artifact | `model`, `vec`, `metric`, `config`, `split`, `data`, `viz` | `model` |
| **LAYER** | Capa de datos | `slv`, `gld` | `gld` |
| **NOMBRE** | Descriptor específico | snake_case | `tfidf_lr` |
| **VERSION** | Versión numérica | `v01`, `v02` | `v01` |
| **EXT** | Extensión de archivo | `.joblib`, `.json`, `.csv`, `.npy`, `.png` | `.joblib` |

---

## 📂 Categorías de Artifacts

### 1. **model** - Modelos de ML/DL

**Formato:**
```
{ENFOQUE}_model_{LAYER}_{ALGORITMO}_{VERSION}.joblib
```

**Ejemplos:**
```bash
BSL_model_gld_tfidf_lr_v01.joblib              # Baseline TF-IDF + LogReg
BSL_model_slv_xlm_roberta_v01.pt               # Baseline XLM-RoBERTa
ENR_model_gld_tfidf_lr_v01.joblib              # Enriched TF-IDF + LogReg + Ontology
ENR_model_gld_svm_v01.joblib                   # Enriched SVM
ENR_model_gld_ensemble_v01.joblib              # Enriched Ensemble
```

**Actual → Propuesto:**
```bash
# Renombrar existentes
model_lr_enriched.joblib                       → ENR_model_gld_tfidf_lr_v01.joblib
model_lr_text_tab.joblib                       → BSL_model_gld_tfidf_lr_v02.joblib (¿o ENR?)
```

---

### 2. **vec** - Vectorizadores (TF-IDF, embeddings)

**Formato:**
```
{ENFOQUE}_vec_{LAYER}_{TIPO}_{VERSION}.joblib
```

**Ejemplos:**
```bash
BSL_vec_gld_tfidf_v01.joblib                   # Baseline TF-IDF
ENR_vec_gld_tfidf_v01.joblib                   # Enriched TF-IDF
BSL_vec_slv_tfidf_v01.joblib                   # TF-IDF en silver
```

**Actual → Propuesto:**
```bash
tfidf_vectorizer_baseline.joblib               → BSL_vec_gld_tfidf_v01.joblib
tfidf_vectorizer_enriched.joblib               → ENR_vec_gld_tfidf_v01.joblib
tfidf_vectorizer.joblib                        → BSL_vec_gld_tfidf_v00.joblib (¿obsoleto?)
```

---

### 3. **fe** - Feature Engineering (extractores, enriquecedores)

**Formato:**
```
{ENFOQUE}_fe_{LAYER}_{TIPO}_{VERSION}.joblib
```

**Ejemplos:**
```bash
ENR_fe_gld_ontology_extractor_v01.joblib       # Extractor ontológico
ENR_fe_gld_ontology_enricher_v01.joblib        # Enriquecedor semántico
BSL_fe_gld_top_features_v01.joblib             # Top features baseline
```

**Actual → Propuesto:**
```bash
enriched_feature_extractor.joblib              → ENR_fe_gld_ontology_extractor_v01.joblib
ontology_enricher.joblib                       → ENR_fe_gld_ontology_enricher_v01.joblib
top_features.joblib                            → BSL_fe_gld_top_features_v01.joblib
```

---

### 4. **pipeline** - Pipelines completos

**Formato:**
```
{ENFOQUE}_pipeline_{LAYER}_{NOMBRE}_{VERSION}.joblib
```

**Ejemplos:**
```bash
ENR_pipeline_gld_tfidf_lr_v01.joblib           # Pipeline completo enriquecido
BSL_pipeline_gld_tfidf_lr_v01.joblib           # Pipeline baseline
ENR_pipeline_gld_ensemble_v01.joblib           # Pipeline ensemble
```

**Actual → Propuesto:**
```bash
pipeline_enriched.joblib                       → ENR_pipeline_gld_tfidf_lr_v01.joblib
modelo_enriquecido_artifacts.joblib            → ENR_pipeline_gld_full_artifacts_v01.joblib
```

---

### 5. **metric** - Métricas y evaluaciones

**Formato:**
```
{ENFOQUE}_metric_{LAYER}_{NOMBRE}_{VERSION}.json
```

**Ejemplos:**
```bash
BSL_metric_gld_performance_v01.json            # Métricas baseline
ENR_metric_gld_performance_v01.json            # Métricas enriquecidas
CMP_metric_gld_bsl_vs_enr_v01.json             # Comparación (prefijo especial CMP)
```

**Actual → Propuesto:**
```bash
metrics_baseline.json                          → BSL_metric_gld_performance_v01.json
metrics_enriched.json                          → ENR_metric_gld_performance_v01.json
enriched_vs_baseline_comparison.json           → CMP_metric_gld_bsl_vs_enr_v01.json
scientific_diagnosis_enriched_vs_baseline.json → CMP_metric_gld_diagnosis_v01.json
scientific_improvements_results.json           → ENR_metric_gld_improvements_v01.json
metricas_basicas.json                          → BSL_metric_gld_basic_v01.json
```

---

### 6. **config** - Configuraciones y metadatos

**Formato:**
```
{ENFOQUE}_config_{LAYER}_{NOMBRE}_{VERSION}.json
```

**Ejemplos:**
```bash
BSL_config_gld_label_map_v01.json              # Mapeo de labels
BSL_config_slv_class_weights_v01.json          # Pesos de clases
ENR_config_gld_metadata_v01.json               # Metadatos enriquecidos
ENR_config_gld_features_active_v01.json        # Features activas
```

**Actual → Propuesto:**
```bash
label_map.json                                 → BSL_config_gld_label_map_v01.json
class_weights.json                             → BSL_config_slv_class_weights_v01.json
gold_enriched_metadata.json                    → ENR_config_gld_metadata_v01.json
enriched_meta.joblib                           → ENR_config_gld_metadata_v01.joblib
features_en_uso.json                           → ENR_config_gld_features_active_v01.json
inference_defaults.json                        → BSL_config_gld_inference_defaults_v01.json
model_info.json                                → BSL_config_gld_model_info_v01.json
model_info_enriched.json                       → ENR_config_gld_model_info_v01.json
```

---

### 7. **split** - Splits de datos (train/val/test)

**Formato:**
```
{ENFOQUE}_split_{LAYER}_{NOMBRE}_{VERSION}.{joblib|npy}
```

**Ejemplos:**
```bash
BSL_split_gld_train_val_test_v01.joblib        # Splits baseline
ENR_split_gld_train_val_test_v01.joblib        # Splits enriquecidos
BSL_split_gld_test_idx_v01.npy                 # Índices de test (NumPy)
```

**Actual → Propuesto:**
```bash
split_indices.joblib                           → BSL_split_gld_train_val_test_v01.joblib
split_indices_enriched.joblib                  → ENR_split_gld_train_val_test_v01.joblib
idx_test.npy                                   → BSL_split_gld_test_idx_v01.npy
```

---

### 8. **data** - Datasets procesados (léxicos, vocabularios)

**Formato:**
```
{ENFOQUE}_data_{LAYER}_{NOMBRE}_{VERSION}.{csv|json|parquet}
```

**Ejemplos:**
```bash
BSL_data_gld_lexicon_ir_v01.csv                # Léxico IR baseline
BSL_data_gld_lexicon_ir_v01.json               # Léxico IR (JSON)
ENR_data_gld_ontology_coverage_v01.json        # Cobertura ontológica
ENR_data_gld_improvement_recs_v01.json         # Recomendaciones de mejora
```

**Actual → Propuesto:**
```bash
lexico_prototipo.csv                           → BSL_data_gld_lexicon_ir_v01.csv
lexico_prototipo.json                          → BSL_data_gld_lexicon_ir_v01.json
ontology_coverage_summary.json                 → ENR_data_gld_ontology_coverage_v01.json
ontology_improvement_recommendations.json      → ENR_data_gld_improvement_recs_v01.json
language_parity_report.json                    → CMP_data_gld_language_parity_v01.json
resumen_completo.json                          → SUM_data_gld_executive_summary_v01.json
```

---

### 9. **viz** - Visualizaciones y reportes gráficos

**Formato:**
```
{ENFOQUE}_viz_{LAYER}_{NOMBRE}_{VERSION}.{png|pdf|html}
```

**Ejemplos:**
```bash
ENR_viz_gld_ontology_hierarchy_v01.png         # Jerarquía ontológica
BSL_viz_gld_confusion_matrix_v01.png           # Matriz de confusión baseline
ENR_viz_gld_feature_importance_v01.png         # Importancia de features
CMP_viz_gld_bsl_vs_enr_v01.png                 # Comparación visual
```

**Actual (no existen en artifacts/, están en outputs/):**
```bash
# outputs/ontology_viz/
ENR_viz_gld_class_hierarchy_v01.png
ENR_viz_gld_skos_concepts_v01.csv

# data/reports/
comparacion_ab.png                             → CMP_viz_gld_ab_comparison_v01.png
```

---

## 🔤 Prefijos Especiales

Además de `BSL` y `ENR`, se definen prefijos especiales:

| Prefijo | Significado | Uso |
|---------|-------------|-----|
| **CMP** | **Comparison** | Comparaciones BSL vs ENR |
| **SUM** | **Summary** | Resúmenes ejecutivos generales |
| **GEN** | **Generic** | Artifacts no específicos de enfoque |
| **EXP** | **Experimental** | Pruebas temporales (no producción) |

**Ejemplos:**
```bash
CMP_metric_gld_bsl_vs_enr_v01.json             # Comparación de métricas
SUM_data_gld_executive_summary_v01.json        # Resumen completo del proyecto
GEN_config_gld_label_map_v01.json              # Label map usado por todos
EXP_model_gld_test_svm_v01.joblib              # Modelo experimental SVM
```

---

## 📁 Estructura de Directorios Propuesta

```bash
artifacts/
├── BSL/                                       # Todos los artifacts baseline
│   ├── models/
│   │   ├── BSL_model_gld_tfidf_lr_v01.joblib
│   │   └── BSL_model_slv_xlm_roberta_v01.pt
│   ├── vectorizers/
│   │   └── BSL_vec_gld_tfidf_v01.joblib
│   ├── metrics/
│   │   └── BSL_metric_gld_performance_v01.json
│   └── configs/
│       └── BSL_config_gld_label_map_v01.json
│
├── ENR/                                       # Todos los artifacts enriquecidos
│   ├── models/
│   │   └── ENR_model_gld_tfidf_lr_v01.joblib
│   ├── vectorizers/
│   │   └── ENR_vec_gld_tfidf_v01.joblib
│   ├── feature_engineering/
│   │   ├── ENR_fe_gld_ontology_extractor_v01.joblib
│   │   └── ENR_fe_gld_ontology_enricher_v01.joblib
│   ├── pipelines/
│   │   └── ENR_pipeline_gld_tfidf_lr_v01.joblib
│   ├── metrics/
│   │   └── ENR_metric_gld_performance_v01.json
│   └── configs/
│       └── ENR_config_gld_metadata_v01.json
│
├── CMP/                                       # Comparaciones BSL vs ENR
│   ├── CMP_metric_gld_bsl_vs_enr_v01.json
│   └── CMP_viz_gld_performance_comparison_v01.png
│
├── SHARED/                                    # Artifacts compartidos
│   ├── GEN_config_gld_label_map_v01.json
│   ├── GEN_split_gld_test_idx_v01.npy
│   └── SUM_data_gld_executive_summary_v01.json
│
└── EXPERIMENTAL/                              # Pruebas temporales
    └── EXP_model_gld_test_bert_v01.pt
```

**Ventajas:**
- ✅ Separación clara de enfoques
- ✅ Fácil localización de artifacts relacionados
- ✅ Comparaciones en directorio dedicado
- ✅ Artifacts compartidos claramente identificados

---

## 🔄 Alternativa: Estructura Flat (Mantener Actual)

Si prefieres mantener estructura plana (todos los artifacts en `artifacts/`):

```bash
artifacts/
├── BSL_model_gld_tfidf_lr_v01.joblib
├── BSL_vec_gld_tfidf_v01.joblib
├── BSL_metric_gld_performance_v01.json
├── ENR_model_gld_tfidf_lr_v01.joblib
├── ENR_vec_gld_tfidf_v01.joblib
├── ENR_pipeline_gld_tfidf_lr_v01.joblib
├── ENR_fe_gld_ontology_extractor_v01.joblib
├── CMP_metric_gld_bsl_vs_enr_v01.json
└── GEN_config_gld_label_map_v01.json
```

**Ventajas:**
- ✅ Más simple de implementar (solo renombrar)
- ✅ No requiere reorganización de código
- ✅ Alfabéticamente agrupado por prefijo

**Desventajas:**
- ⚠️ Puede ser confuso con 50+ artifacts
- ⚠️ Mezcla diferentes categorías

---

## 📊 Ejemplos Completos por Notebook

### BSL_ML_gld_tfidf_lr_01.ipynb

**Artifacts generados:**
```bash
# Modelos
BSL_model_gld_tfidf_lr_v01.joblib              # Logistic Regression

# Vectorizadores
BSL_vec_gld_tfidf_v01.joblib                   # TF-IDF vectorizer

# Métricas
BSL_metric_gld_performance_v01.json            # Métricas de rendimiento

# Configuraciones
BSL_config_gld_label_map_v01.json              # Mapeo de labels

# Datos
BSL_data_gld_lexicon_ir_v01.csv                # Léxico IR
BSL_data_gld_lexicon_ir_v01.json               # Léxico IR (JSON)

# Splits
BSL_split_gld_train_val_test_v01.joblib        # Índices de splits
```

### ENR_ML_gld_tfidf_lr_01.ipynb

**Artifacts generados:**
```bash
# Modelos
ENR_model_gld_tfidf_lr_v01.joblib              # LogReg enriquecido

# Pipelines
ENR_pipeline_gld_tfidf_lr_v01.joblib           # Pipeline completo

# Vectorizadores
ENR_vec_gld_tfidf_v01.joblib                   # TF-IDF enriquecido

# Feature Engineering
ENR_fe_gld_ontology_extractor_v01.joblib       # Extractor ontológico
ENR_fe_gld_ontology_enricher_v01.joblib        # Enriquecedor

# Métricas
ENR_metric_gld_performance_v01.json            # Métricas de rendimiento
ENR_metric_gld_improvements_v01.json           # Mejoras científicas

# Configuraciones
ENR_config_gld_metadata_v01.json               # Metadatos
ENR_config_gld_features_active_v01.json        # Features activas

# Splits
ENR_split_gld_train_val_test_v01.joblib        # Splits enriquecidos

# Datos
ENR_data_gld_ontology_coverage_v01.json        # Cobertura ontológica
ENR_data_gld_improvement_recs_v01.json         # Recomendaciones

# Comparaciones (prefijo CMP)
CMP_metric_gld_bsl_vs_enr_v01.json             # Comparación BSL vs ENR
CMP_metric_gld_diagnosis_v01.json              # Diagnóstico científico
```

### BSL_DL_slv_xlm_roberta_01.ipynb

**Artifacts generados:**
```bash
# Modelos (PyTorch)
BSL_model_slv_xlm_roberta_v01.pt               # Modelo XLM-RoBERTa

# Configuraciones
BSL_config_slv_class_weights_v01.json          # Pesos de clases

# Checkpoints (Lightning)
BSL_checkpoint_slv_xlm_roberta_epoch05_v01.ckpt

# Visualizaciones
BSL_viz_slv_training_curves_v01.png            # Curvas de entrenamiento
BSL_viz_slv_confusion_matrix_v01.png           # Matriz de confusión
```

### ENR_VIZ_gld_ontology_01.ipynb

**Artifacts generados:**
```bash
# Visualizaciones
ENR_viz_gld_class_hierarchy_v01.png            # Jerarquía de clases
ENR_viz_gld_property_graph_v01.png             # Grafo de propiedades
ENR_viz_gld_skos_concepts_v01.png              # Conceptos SKOS

# Datos exportados
ENR_data_gld_skos_concepts_v01.csv             # Tabla de conceptos SKOS
ENR_data_gld_owl_classes_v01.csv               # Tabla de clases OWL
```

---

## 🔢 Versionamiento

### Estrategia de Versiones

**Formato:** `v{MAJOR}{MINOR}`

| Versión | Cambio | Ejemplo |
|---------|--------|---------|
| `v01` | Primera versión | `BSL_model_gld_tfidf_lr_v01.joblib` |
| `v02` | Mejora incremental | `BSL_model_gld_tfidf_lr_v02.joblib` |
| `v03` | Nueva arquitectura | `BSL_model_gld_tfidf_lr_v03.joblib` |

### Criterios de Incremento

**Incrementar versión cuando:**
- ✅ Cambian hiperparámetros del modelo
- ✅ Se modifica el dataset de entrenamiento
- ✅ Se agregan/eliminan features
- ✅ Cambia la arquitectura del modelo

**NO incrementar versión cuando:**
- ❌ Solo cambias el nombre del archivo
- ❌ Mueves el archivo a otro directorio
- ❌ Actualizas documentación

### Ejemplo de Evolución

```bash
# Versión inicial
BSL_model_gld_tfidf_lr_v01.joblib              # Primera versión

# Optimizas hiperparámetros
BSL_model_gld_tfidf_lr_v02.joblib              # C=10, max_iter=200

# Agregas regularización L1
BSL_model_gld_tfidf_lr_v03.joblib              # penalty='l1'

# Cambias a SVM (nuevo nombre)
BSL_model_gld_svm_v01.joblib                   # Nuevo algoritmo
```

---

## 🚀 Migración de Artifacts Actuales

### Plan de Migración

**Opción A: Migración Inmediata (Recomendado)**
1. Crear script de renombrado automático
2. Ejecutar renombrado de todos los artifacts
3. Actualizar referencias en notebooks y scripts
4. Validar con `make validate`
5. Commit con mensaje descriptivo

**Opción B: Migración Gradual**
1. Mantener artifacts actuales
2. Nuevos artifacts usan nomenclatura nueva
3. Renombrar artifacts antiguos cuando se usan
4. Deprecar gradualmente nombres viejos

### Script de Migración

```python
# scripts/migrate_artifacts.py

import shutil
from pathlib import Path

MIGRATIONS = {
    # Modelos
    "model_lr_enriched.joblib": "ENR_model_gld_tfidf_lr_v01.joblib",

    # Vectorizadores
    "tfidf_vectorizer_baseline.joblib": "BSL_vec_gld_tfidf_v01.joblib",
    "tfidf_vectorizer_enriched.joblib": "ENR_vec_gld_tfidf_v01.joblib",

    # Feature Engineering
    "enriched_feature_extractor.joblib": "ENR_fe_gld_ontology_extractor_v01.joblib",
    "ontology_enricher.joblib": "ENR_fe_gld_ontology_enricher_v01.joblib",

    # Pipelines
    "pipeline_enriched.joblib": "ENR_pipeline_gld_tfidf_lr_v01.joblib",

    # Métricas
    "metrics_baseline.json": "BSL_metric_gld_performance_v01.json",
    "metrics_enriched.json": "ENR_metric_gld_performance_v01.json",
    "enriched_vs_baseline_comparison.json": "CMP_metric_gld_bsl_vs_enr_v01.json",

    # Configuraciones
    "label_map.json": "GEN_config_gld_label_map_v01.json",
    "class_weights.json": "BSL_config_slv_class_weights_v01.json",
    "gold_enriched_metadata.json": "ENR_config_gld_metadata_v01.json",

    # Splits
    "split_indices.joblib": "BSL_split_gld_train_val_test_v01.joblib",
    "split_indices_enriched.joblib": "ENR_split_gld_train_val_test_v01.joblib",
    "idx_test.npy": "BSL_split_gld_test_idx_v01.npy",

    # Datos
    "lexico_prototipo.csv": "BSL_data_gld_lexicon_ir_v01.csv",
    "lexico_prototipo.json": "BSL_data_gld_lexicon_ir_v01.json",
}

def migrate_artifacts(dry_run=True):
    artifacts_dir = Path("artifacts")

    for old_name, new_name in MIGRATIONS.items():
        old_path = artifacts_dir / old_name
        new_path = artifacts_dir / new_name

        if old_path.exists():
            print(f"📦 {old_name} → {new_name}")
            if not dry_run:
                shutil.move(old_path, new_path)
        else:
            print(f"⚠️  {old_name} (no existe)")

    print(f"\n✅ Migración {'simulada' if dry_run else 'completada'}")
    print(f"📊 {len(MIGRATIONS)} artifacts procesados")

if __name__ == "__main__":
    # Dry run primero
    migrate_artifacts(dry_run=True)

    # Ejecutar para real
    # migrate_artifacts(dry_run=False)
```

---

## 📋 Tabla de Migración Completa

| Archivo Actual | Archivo Propuesto | Categoría |
|---------------|-------------------|-----------|
| `model_lr_enriched.joblib` | `ENR_model_gld_tfidf_lr_v01.joblib` | model |
| `model_lr_text_tab.joblib` | `BSL_model_gld_tfidf_lr_v02.joblib` | model |
| `tfidf_vectorizer_baseline.joblib` | `BSL_vec_gld_tfidf_v01.joblib` | vec |
| `tfidf_vectorizer_enriched.joblib` | `ENR_vec_gld_tfidf_v01.joblib` | vec |
| `tfidf_vectorizer.joblib` | `BSL_vec_gld_tfidf_v00.joblib` | vec (obsoleto) |
| `enriched_feature_extractor.joblib` | `ENR_fe_gld_ontology_extractor_v01.joblib` | fe |
| `ontology_enricher.joblib` | `ENR_fe_gld_ontology_enricher_v01.joblib` | fe |
| `top_features.joblib` | `BSL_fe_gld_top_features_v01.joblib` | fe |
| `pipeline_enriched.joblib` | `ENR_pipeline_gld_tfidf_lr_v01.joblib` | pipeline |
| `modelo_enriquecido_artifacts.joblib` | `ENR_pipeline_gld_full_artifacts_v01.joblib` | pipeline |
| `metrics_baseline.json` | `BSL_metric_gld_performance_v01.json` | metric |
| `metrics_enriched.json` | `ENR_metric_gld_performance_v01.json` | metric |
| `enriched_vs_baseline_comparison.json` | `CMP_metric_gld_bsl_vs_enr_v01.json` | metric |
| `scientific_diagnosis_enriched_vs_baseline.json` | `CMP_metric_gld_diagnosis_v01.json` | metric |
| `scientific_improvements_results.json` | `ENR_metric_gld_improvements_v01.json` | metric |
| `metricas_basicas.json` | `BSL_metric_gld_basic_v01.json` | metric |
| `label_map.json` | `GEN_config_gld_label_map_v01.json` | config |
| `class_weights.json` | `BSL_config_slv_class_weights_v01.json` | config |
| `gold_enriched_metadata.json` | `ENR_config_gld_metadata_v01.json` | config |
| `enriched_meta.joblib` | `ENR_config_gld_metadata_v01.joblib` | config |
| `features_en_uso.json` | `ENR_config_gld_features_active_v01.json` | config |
| `inference_defaults.json` | `BSL_config_gld_inference_defaults_v01.json` | config |
| `model_info.json` | `BSL_config_gld_model_info_v01.json` | config |
| `model_info_enriched.json` | `ENR_config_gld_model_info_v01.json` | config |
| `split_indices.joblib` | `BSL_split_gld_train_val_test_v01.joblib` | split |
| `split_indices_enriched.joblib` | `ENR_split_gld_train_val_test_v01.joblib` | split |
| `idx_test.npy` | `BSL_split_gld_test_idx_v01.npy` | split |
| `lexico_prototipo.csv` | `BSL_data_gld_lexicon_ir_v01.csv` | data |
| `lexico_prototipo.json` | `BSL_data_gld_lexicon_ir_v01.json` | data |
| `ontology_coverage_summary.json` | `ENR_data_gld_ontology_coverage_v01.json` | data |
| `ontology_improvement_recommendations.json` | `ENR_data_gld_improvement_recs_v01.json` | data |
| `language_parity_report.json` | `CMP_data_gld_language_parity_v01.json` | data |
| `resumen_completo.json` | `SUM_data_gld_executive_summary_v01.json` | data |

**Total:** 33 artifacts a migrar

---

## 🎨 Ejemplos de Uso en Código

### Guardar Artifacts

```python
from pathlib import Path
import joblib
import json

ARTIFACTS_DIR = Path("artifacts")

# Guardar modelo
model_path = ARTIFACTS_DIR / "ENR_model_gld_tfidf_lr_v01.joblib"
joblib.dump(model, model_path)

# Guardar vectorizador
vec_path = ARTIFACTS_DIR / "ENR_vec_gld_tfidf_v01.joblib"
joblib.dump(vectorizer, vec_path)

# Guardar métricas
metrics_path = ARTIFACTS_DIR / "ENR_metric_gld_performance_v01.json"
with open(metrics_path, 'w') as f:
    json.dump(metrics, f, indent=2)

# Guardar feature extractor
fe_path = ARTIFACTS_DIR / "ENR_fe_gld_ontology_extractor_v01.joblib"
joblib.dump(feature_extractor, fe_path)
```

### Cargar Artifacts

```python
# Cargar modelo
model = joblib.load(ARTIFACTS_DIR / "ENR_model_gld_tfidf_lr_v01.joblib")

# Cargar vectorizador
vectorizer = joblib.load(ARTIFACTS_DIR / "ENR_vec_gld_tfidf_v01.joblib")

# Cargar métricas
with open(ARTIFACTS_DIR / "ENR_metric_gld_performance_v01.json") as f:
    metrics = json.load(f)

# Cargar comparación
with open(ARTIFACTS_DIR / "CMP_metric_gld_bsl_vs_enr_v01.json") as f:
    comparison = json.load(f)
```

### Versionamiento en Notebooks

```python
# En notebook ENR_ML_gld_tfidf_lr_01.ipynb

# Definir versión actual
MODEL_VERSION = "v01"

# Construir nombres de artifacts
model_name = f"ENR_model_gld_tfidf_lr_{MODEL_VERSION}.joblib"
vec_name = f"ENR_vec_gld_tfidf_{MODEL_VERSION}.joblib"
metric_name = f"ENR_metric_gld_performance_{MODEL_VERSION}.json"

# Guardar con versión
joblib.dump(model, ARTIFACTS_DIR / model_name)
joblib.dump(vectorizer, ARTIFACTS_DIR / vec_name)
```

---

## 📝 Recomendaciones Finales

### ✅ DO (Hacer)

1. **Usar prefijos BSL/ENR/CMP/GEN/SUM consistentemente**
2. **Incluir versión en todos los artifacts** (`_v01`, `_v02`)
3. **Documentar cada artifact en `artifacts/README.md`**
4. **Actualizar versión cuando cambien hiperparámetros o datos**
5. **Usar nombres descriptivos** (`tfidf_lr` mejor que `model1`)
6. **Mantener extensiones apropiadas** (`.joblib`, `.json`, `.csv`)

### ❌ DON'T (No Hacer)

1. **No usar nombres ambiguos** (`model.joblib`, `data.csv`)
2. **No omitir el layer** (`slv` o `gld`)
3. **No usar guiones** (`-`) - usar guiones bajos (`_`)
4. **No mezclar camelCase y snake_case**
5. **No versionar con fechas** (`_20241103`) - usar `_v01`
6. **No crear artifacts sin documentar**

---

## 🔗 Integración con Git

### .gitattributes

```bash
# Artifacts grandes con Git LFS
artifacts/**/*.joblib filter=lfs diff=lfs merge=lfs -text
artifacts/**/*.pt filter=lfs diff=lfs merge=lfs -text
artifacts/**/*.npy filter=lfs diff=lfs merge=lfs -text
artifacts/**/*.parquet filter=lfs diff=lfs merge=lfs -text

# JSON y CSV como texto
artifacts/**/*.json text
artifacts/**/*.csv text
```

### .gitignore (Excluir experimentales)

```bash
# Ignorar artifacts experimentales
artifacts/EXPERIMENTAL/
artifacts/EXP_*.joblib
artifacts/EXP_*.json
```

---

## 📊 Próximos Pasos

1. **Revisar propuesta** - Confirmar nomenclatura con equipo
2. **Crear script de migración** - Automatizar renombrado
3. **Dry run** - Simular migración sin modificar archivos
4. **Ejecutar migración** - Renombrar todos los artifacts
5. **Actualizar notebooks** - Cambiar referencias a artifacts
6. **Actualizar README.md** - Documentar nueva estructura
7. **Commit atómico** - Un commit con toda la migración
8. **Validar** - Ejecutar `make validate` para verificar

---

**Próxima acción sugerida:**
¿Prefieres estructura jerárquica (BSL/, ENR/, CMP/) o flat (todos en artifacts/)?

Después de decidir, puedo:
1. Generar el script de migración completo
2. Ejecutar la migración (dry run primero)
3. Actualizar todas las referencias en notebooks
4. Crear documentación final
