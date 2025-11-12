# Análisis de Sentimiento en Reddit con Enriquecimiento Ontológico

Tesis de Ingeniería. Análisis comparativo de clasificación de sentimientos en posts de Reddit usando TF-IDF baseline y TF-IDF con rasgos ontológicos (RRO, Reddit Representation Ontology).

Este documento es de orientación académica. La información operacional (instalación y ejecución) se encuentra en `Documents/Operations/`.

## Tabla de contenidos

- Resumen / Abstract
- Objetivos y Pregunta de Investigación
- Dataset
- Metodología / Methodology
- Experimentos / Experiments
- Resultados / Results
- Discusión / Discussion
- Ética y Cumplimiento / Ethics & Compliance
- Reproducibilidad / Reproducibility
- Cómo citar / How to Cite
- Referencias / References

## Resumen / Abstract

Este proyecto implementa un pipeline de análisis de sentimiento en posts de Reddit. Se comparan dos enfoques: (i) baseline con TF-IDF y regresión logística; (ii) modelo enriquecido que añade rasgos derivados de una ontología de dominio (RRO). El dataset actual depurado contiene 35,855 posts únicos con 0% de duplicados críticos. La arquitectura de datos sigue el patrón Medallion (Bronze → Silver → Gold). Los resultados, reproducibles a partir de artifacts versionados, se presentan más abajo y se actualizan desde archivos JSON.

English (short): We implement a sentiment analysis pipeline for Reddit posts, comparing a TF-IDF logistic regression baseline against an ontology-enriched variant (RRO). The cleaned dataset contains 35,855 unique posts. The Medallion architecture structures the data flow. Results are reproducible from versioned JSON artifacts.

## Objetivos y Pregunta de Investigación

- Objetivo general: evaluar si el enriquecimiento ontológico contribuye a mejorar el desempeño en clasificación de sentimientos.
- Pregunta: ¿El uso de rasgos semánticos derivados de ontología (RRO) mejora métricas como F1-macro frente a un baseline TF-IDF?

## Dataset

### Capas de Datos (Medallion Architecture)

#### **Silver Layer** (Datos Limpios)
- Origen: Reddit API (PRAW) [19][20]
- Periodo: Agosto–Septiembre 2025
- Posts: 35,855 únicos (0% duplicación)
- Columnas: 88
- Nota histórica: versiones previas ~733k filas por duplicación; tras depuración se consolidó a 35,855 únicos

#### **Gold Layer v05** (Datos Enriquecidos) ⭐ **NUEVO**
- **Archivo**: `data/gold/gold_enriched_ontology_v05.parquet`
- **Posts**: 1,614 anotados manualmente (100% preservados)
- **Columnas**: 127 (texto + metadata + baseline + **37 features ontológicas**)
- **Cobertura ontológica**: **91.76%** (1,481 posts enriquecidos)
- **Fallback**: 8.24% (133 posts con `ont_*=0.0`, no eliminados)
- **Splits**: Train=968 (60%), Val=323 (20%), Test=323 (20%)
- **Labels**: Negativo=242, Neutro=561, Positivo=811
- **SHA-256**: `2d016aa3d3db404ad82f04d7a1477b655792731e63651a013df5fb182b369b87`

**📖 Guía completa**: [`Documents/Operations/USO_DATASET_ENRIQUECIDO.md`](Documents/Operations/USO_DATASET_ENRIQUECIDO.md)

**✅ Quick Start**: `python src/ontology/quick_start_gold_enrichment.py`

Tabla histórica resumida:

| Capa | Versión | Filas | Columnas | Notas |
|------|---------|------:|---------:|-------|
| Silver | Pre-depuración | ~733,000 | 129 | Duplicación por id y uniones auxiliares |
| Silver | Actual | 35,855 | 88 | Deduplicación y validación |
| **Gold** | **v05** | **1,614** | **127** | **Enriquecimiento ontológico + fallback completo** ⭐ |

## Metodología / Methodology

### Pipeline de Datos
- **Arquitectura Medallion** (Bronze → Silver → Gold)
- **Ontología v04**: OWL 2 / SKOS modular (750 triples RDF, 119 mappings)
- **Enriquecimiento**: 37 features ontológicas derivadas automáticamente
- **Validación**: SHACL para consistencia semántica

### Modelado
- **Representación textual**: TF-IDF [5]
- **Clasificador base**: LogisticRegression de scikit-learn [4]
- **Features ontológicas (37)**:
  - 10 conceptos de dominio (IA, ML, Tecnología, Datos, Algoritmo, Robot, Automatización, Ética, Innovación, Futuro)
  - 4 emociones VAD (miedo, ira, alegría, tristeza)
  - 3 modificadores de polaridad (intensificador, negación, atenuador)
  - 20 métricas compuestas (densidades, ratios, diversidad, complejidad)
- **División de datos**: 60/20/20 (train/val/test) sin overlap
- **Evaluación**: F1-macro, precision, recall (macro y weighted)

**📖 Documentación**:
- **Dataset**: [`Documents/Technical/GUIA_USO_DATASET_GOLD_v05.md`](Documents/Technical/GUIA_USO_DATASET_GOLD_v05.md)
- **Ontología**: [`Documents/Technical/DOCUMENTACION_ONTOLOGIA_v04.md`](Documents/Technical/DOCUMENTACION_ONTOLOGIA_v04.md)
- **Índice completo**: [`Documents/Technical/README.md`](Documents/Technical/README.md)

English notes: We use TF-IDF [5] and scikit-learn LogisticRegression [4]; ontology with OWL 2 and SHACL [8][9].

## Experimentos / Experiments

- Baseline: TF-IDF + LogisticRegression (scikit-learn) [4][5].
- Enriched: TF-IDF + rasgos ontológicos (RRO) [8][9].
- Los experimentos generan artifacts (modelos, métricas) en `artifacts/`.

## Resultados / Results

Los siguientes resultados se generan automáticamente desde los archivos JSON en `artifacts/`.

<!-- RESULTS_TABLE_START -->
| Modelo | Accuracy | F1 Macro | Precision Macro | F1 Weighted |
|--------|----------|----------|-----------------|-------------|
| Baseline (TF-IDF + LR) | 0.619 | 0.562 | 0.5814207650273224 | - |
| Enriched (TF-IDF + Ontology) | 0.576 | 0.554 | - | 0.5766457716087523 |
<!-- RESULTS_TABLE_END -->

Notas:
- Las cifras se actualizan leyendo `artifacts/BSL/metrics/BSL_metric_gld_performance_v01.json` y `artifacts/ENR/metrics/ENR_metric_gld_performance_v01.json`.

## Discusión / Discussion

Los resultados deben interpretarse considerando el desbalance de clases y la naturaleza de los rasgos ontológicos. La métrica F1-macro es prioritaria para evaluar el balance entre clases.

## Ética y Cumplimiento / Ethics & Compliance

- Cumplimiento con términos y políticas de Reddit API [19][20].
- Respeto a limitaciones de rate limiting y uso responsable.
- No publicación de datos sensibles ni información personal identificable.
- Uso de datos con fines académicos.
- Consideraciones de sesgo: selección de subreddits y periodo temporal.

Se amplía en `Documents/Operations/ethics-and-compliance.md`.

## Reproducibilidad / Reproducibility

- Versiones de Python y librerías: ver `requirements.txt` y `Documents/Operations/environment-setup.md`.
- Comandos de ejecución: ver `Documents/Operations/deployment.md` y `Documents/Operations/environment-setup.md`.
- Artifacts versionados en `artifacts/`.
- Semillas: se recomienda `random_state = 42` de forma consistente.

## Cómo citar / How to Cite

Consulte `CITATION.cff` en la raíz del repositorio.

## Referencias / References

Las referencias completas se encuentran en `Documents/References/bibliography.md` con estilo numérico. Citas principales en este documento: TF-IDF [5], scikit-learn [4], OWL/SHACL [8][9], Reddit API [19][20].

## Nomenclatura de Artifacts
## Mapa de documentación secundaria

| Categoría | Ubicación | Contenido principal |
|-----------|-----------|---------------------|
| Arquitectura | `Documents/Architecture/` | C4 overview, contenedores, secuencias (`architecture-overview.md`, `arquitectura-detallada.md`, `sequence-core-flows.md`) |
| Técnica | `Documents/Technical/` | EDA del dataset (silver), comparación de modelos, esquemas de datos (si aplica) |
| Operaciones | `Documents/Operations/` | Setup de entorno, despliegue, validación, ética, pruebas, troubleshooting |
| Referencias | `Documents/References/` | Bibliografía, nomenclatura de artifacts (propuesta, resumen visual, implementación), glosario |
| Ontología | `Documents/Ontology/` | Archivos OWL/TTL, shapes SHACL, módulos de ontología |
| Históricos | `Deprecated/` | Índices y artifacts legacy, diseño previo |


El proyecto usa una **nomenclatura estándar** para todos los artifacts generados (modelos, métricas, configuraciones):

### Formato General

```
{ENFOQUE}_{CATEGORIA}_{LAYER}_{NOMBRE}_{VERSION}.{EXT}
```

### Componentes

| Componente | Descripción | Valores Posibles | Ejemplo |
|-----------|-------------|------------------|---------|
| **ENFOQUE** | Enfoque experimental | `BSL`, `ENR`, `CMP`, `GEN`, `SUM`, `EXP` | `BSL`, `ENR` |
| **CATEGORIA** | Tipo de artifact | `model`, `vec`, `fe`, `pipeline`, `metric`, `config`, `split`, `data`, `viz` | `model` |
| **LAYER** | Capa de datos | `slv` (silver), `gld` (gold) | `gld` |
| **NOMBRE** | Descriptor específico | snake_case | `tfidf_lr` |
| **VERSION** | Versión numérica | `v01`, `v02`, ... | `v01` |
| **EXT** | Extensión de archivo | `.joblib`, `.json`, `.csv`, `.npy`, `.png`, `.pt` | `.joblib` |

### Prefijos de Enfoque

| Prefijo | Significado | Descripción | Ejemplo |
|---------|-------------|-------------|---------|
| **BSL** | **Baseline** | Sin enriquecimiento ontológico (features tradicionales) | `BSL_model_gld_tfidf_lr_v01.joblib` |
| **ENR** | **Enriched** | Con enriquecimiento ontológico (37 features semánticas) | `ENR_model_gld_tfidf_lr_v01.joblib` |
| **CMP** | **Comparison** | Comparaciones BSL vs ENR | `CMP_metric_gld_bsl_vs_enr_v01.json` |
| **GEN** | **Generic** | Artifacts compartidos entre enfoques | `GEN_config_gld_label_map_v01.json` |
| **SUM** | **Summary** | Resúmenes ejecutivos del proyecto | `SUM_data_gld_executive_summary_v01.json` |
| **EXP** | **Experimental** | Pruebas temporales (no producción) | `EXP_model_gld_test_bert_v01.pt` |

### Categorías de Artifacts

| Categoría | Prefijo | Descripción | Ejemplo |
|-----------|---------|-------------|---------|
| **Modelos ML/DL** | `model` | Modelos entrenados (sklearn, PyTorch) | `BSL_model_gld_tfidf_lr_v01.joblib` |
| **Vectorizadores** | `vec` | TF-IDF, Word2Vec, embeddings | `BSL_vec_gld_tfidf_v01.joblib` |
| **Feature Engineering** | `fe` | Extractores y enriquecedores | `ENR_fe_gld_ontology_extractor_v01.joblib` |
| **Pipelines** | `pipeline` | Pipelines completos (sklearn) | `ENR_pipeline_gld_tfidf_lr_v01.joblib` |
| **Métricas** | `metric` | Evaluaciones y comparaciones | `BSL_metric_gld_performance_v01.json` |
| **Configuraciones** | `config` | Metadatos, label maps, etc. | `GEN_config_gld_label_map_v01.json` |
| **Splits** | `split` | Índices train/val/test | `BSL_split_gld_train_val_test_v01.joblib` |
| **Datos** | `data` | Léxicos, vocabularios, datasets | `BSL_data_gld_lexicon_ir_v01.csv` |
| **Visualizaciones** | `viz` | Gráficos y reportes visuales | `ENR_viz_gld_confusion_matrix_v01.png` |

### Capas de Datos (LAYER)

El componente **LAYER** indica la capa de procesamiento de datos según la arquitectura Medallion:

| Layer | Nombre | Descripción | Estado de Datos | Directorio |
|-------|--------|-------------|-----------------|------------|
| **slv** | **Silver** | Datos limpios intermedios | - Limpieza básica aplicada<br>- Sin duplicados ni nulos críticos<br>- Formato estandarizado<br>- Sin features enriquecidas<br>- Sin splits definidos | `/data/silver/` |
| **gld** | **Gold** | Datos listos para producción | - Procesamiento completo<br>- Features enriquecidas (si aplica)<br>- Splits train/val/test definidos<br>- Listo para modelado | `/data/gold/` |

**Ejemplos:**
```python
# Modelo entrenado con datos silver (experimentación)
BSL_DL_slv_xlm_roberta_01.ipynb → BSL_model_slv_xlm_roberta_v01.pt

# Modelo entrenado con datos gold (producción)
BSL_ML_gld_tfidf_lr_01.ipynb → BSL_model_gld_tfidf_lr_v01.joblib
```

**Cuándo usar cada layer:**
- **SLV:** Experimentación rápida, iteración de preprocesamiento, prototipos
- **GLD:** Modelos finales, resultados publicables, despliegue a producción

### Estructura de Directorios

Los artifacts se organizan jerárquicamente por enfoque y categoría:

```
artifacts/
├── BSL/                                    # Baseline (sin ontología)
│   ├── models/
│   │   └── BSL_model_gld_tfidf_lr_v01.joblib
│   ├── vectorizers/
│   │   └── BSL_vec_gld_tfidf_v01.joblib
│   ├── metrics/
│   │   └── BSL_metric_gld_performance_v01.json
│   └── configs/
│       └── BSL_config_gld_label_map_v01.json
│
├── ENR/                                    # Enriched (con ontología)
│   ├── models/
│   │   └── ENR_model_gld_tfidf_lr_v01.joblib
│   ├── pipelines/
│   │   └── ENR_pipeline_gld_tfidf_lr_v01.joblib
│   ├── feature_engineering/
│   │   ├── ENR_fe_gld_ontology_extractor_v01.joblib
│   │   └── ENR_fe_gld_ontology_enricher_v01.joblib
│   └── metrics/
│       └── ENR_metric_gld_performance_v01.json
│
├── CMP/                                    # Comparaciones BSL vs ENR
│   ├── metrics/
│   │   ├── CMP_metric_gld_bsl_vs_enr_v01.json
│   │   └── CMP_metric_gld_diagnosis_v01.json
│   └── viz/
│       └── CMP_viz_gld_performance_comparison_v01.png
│
└── SHARED/                                 # Artifacts compartidos
    ├── configs/
    │   └── GEN_config_gld_label_map_v01.json
    └── splits/
        └── GEN_split_gld_test_idx_v01.npy
```

### Uso en Código

El proyecto incluye un módulo de utilidades para generar paths automáticamente:

```python
from src.utils.artifact_paths import get_baseline_manager, get_enriched_manager
import joblib
import json

# Para notebooks/scripts baseline
apm = get_baseline_manager(layer="gld", version="v01")

# Guardar artifacts
model_path = apm.model("tfidf_lr")           # BSL_model_gld_tfidf_lr_v01.joblib
vec_path = apm.vectorizer("tfidf")           # BSL_vec_gld_tfidf_v01.joblib
metric_path = apm.metric("performance")      # BSL_metric_gld_performance_v01.json

joblib.dump(model, model_path)
joblib.dump(vectorizer, vec_path)
with open(metric_path, 'w') as f:
    json.dump(metrics, f, indent=2)

# Para notebooks/scripts enriquecidos
apm_enr = get_enriched_manager(layer="gld", version="v01")

pipeline_path = apm_enr.pipeline("tfidf_lr")                      # ENR_pipeline_gld_tfidf_lr_v01.joblib
fe_path = apm_enr.feature_extractor("ontology_extractor")         # ENR_fe_gld_ontology_extractor_v01.joblib
```

### Ejemplos Completos por Notebook

**BSL_ML_gld_tfidf_lr_01.ipynb (Baseline):**
```
BSL_model_gld_tfidf_lr_v01.joblib          # Logistic Regression (calibrado)
BSL_vec_gld_tfidf_v01.joblib               # TF-IDF vectorizer
BSL_metric_gld_tfidf_lr_v01.json           # Métricas completas (acc: 87.31%, F1: 0.504)
BSL_confusion_matrix_gld_v01.csv           # Matriz de confusión (CSV)
BSL_confusion_matrix_gld_v01.png           # Matriz de confusión (heatmap)
BSL_classification_report_gld_v01.csv      # Reporte por clase
BSL_pr_curves_gld_v01.png                  # Curvas Precision-Recall
```

**ENR_ML_gld_tfidf_lr_01.ipynb (Enriched):**
```
ENR_model_gld_tfidf_lr_v01.joblib          # Logistic Regression + Ontology
ENR_pipeline_gld_tfidf_lr_v01.joblib       # Pipeline completo
ENR_fe_gld_ontology_extractor_v01.joblib   # Extractor de 37 features
ENR_vec_gld_tfidf_v01.joblib               # TF-IDF vectorizer
ENR_metric_gld_performance_v01.json        # Métricas (acc: 78.31%, F1: 0.481)
CMP_metric_gld_bsl_vs_enr_v01.json         # Comparación (+59% F1-macro)
```

### Versionamiento

**Incrementar versión cuando:**
- ✅ Cambian hiperparámetros del modelo
- ✅ Se modifica el dataset de entrenamiento
- ✅ Se agregan/eliminan features
- ✅ Cambia la arquitectura del modelo

**Ejemplo de evolución:**
```
BSL_model_gld_tfidf_lr_v01.joblib    # Primera versión
BSL_model_gld_tfidf_lr_v02.joblib    # Optimizados hiperparámetros (C=10)
BSL_model_gld_tfidf_lr_v03.joblib    # Cambio a regularización L1
BSL_model_gld_svm_v01.joblib         # Nuevo algoritmo (diferente nombre)
```

### Referencias de Nomenclatura

- 📘 **Propuesta completa:** [`Documents/References/NOMENCLATURA_ARTIFACTS_PROPUESTA.md`](Documents/References/NOMENCLATURA_ARTIFACTS_PROPUESTA.md)
- 📊 **Resumen visual:** [`Documents/References/NOMENCLATURA_RESUMEN_VISUAL.md`](Documents/References/NOMENCLATURA_RESUMEN_VISUAL.md)
- ✅ **Implementación:** [`Documents/References/IMPLEMENTACION_NOMENCLATURA_COMPLETADA.md`](Documents/References/IMPLEMENTACION_NOMENCLATURA_COMPLETADA.md)
- 💻 **Código:** [`src/utils/artifact_paths.py`](src/utils/artifact_paths.py)

- 🛡️ **Sistema de validación:** [`Documents/Operations/validation-system.md`](Documents/Operations/validation-system.md)

---

## 🛡️ Sistema de Validación Automática

El proyecto incluye un **sistema de validación automática** que garantiza que todos los archivos sigan el estándar de nomenclatura.

### Instalación

```bash
# Instalar pre-commit hooks
make install-hooks
```

### Validaciones Automáticas

Cada commit ejecuta automáticamente:

- Nomenclatura de notebooks - Formato `ENFOQUE_TIPO_LAYER_MODELO_SEQ.ipynb`
- Nomenclatura de artifacts - Formato `ENFOQUE_CATEGORIA_LAYER_NOMBRE_VERSION.ext`
- Bloqueo de nombres legacy - Previene `tfidf_vectorizer.joblib`, etc.
- Formateo de código (Black)
- Linting (flake8)
- Ordenamiento de imports (isort)

### Comandos de Validación

```bash
# Validación completa (notebooks + artifacts + legacy)
make validate-nomenclature

# Validar solo notebooks
make validate-notebooks

# Validar solo artifacts
make validate-artifacts

# Ejecutar todos los linters
make lint-all
```

### Ejemplo de Uso

```bash
# Crear notebook con nombre correcto
touch notebooks/BSL_ML_gld_new_model_01.ipynb

# Hacer commit (validación automática)
git add notebooks/BSL_ML_gld_new_model_01.ipynb
git commit -m "feat: add new baseline model"

# ✅ Si el nombre es correcto, commit exitoso
# ❌ Si el nombre es incorrecto, commit bloqueado con mensaje de error
```

### CI/CD

GitHub Actions valida automáticamente cada Pull Request:

- Nomenclatura de archivos modificados
- Bloqueo de nombres legacy
- Formateo y linting de código

Ver documentación completa: [`Documents/Operations/validation-system.md`](Documents/Operations/validation-system.md)

---
