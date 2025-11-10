# 🔬 Análisis de Sentimiento en Reddit con Enriquecimiento Ontológico

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

> **Tesis de Ingeniería:** Análisis comparativo de clasificación de sentimientos en posts de Reddit usando TF-IDF baseline vs TF-IDF + features ontológicas (RRO - Reddit Representation Ontology).

**Dataset (SILVER actual):** 35,855 posts únicos (deduplicado) de 13 subreddits (Agosto-Septiembre 2025) – 0% duplicación, 0 nulls críticos, 88 columnas.
**Arquitectura:** Medallion (Bronze → Silver → Gold)
**Modelos:** Logistic Regression baseline (98.47% acc) vs Enriquecido (68.50% acc con desafíos de desbalance)

---

## 📋 Tabla de Contenidos

- [¿Qué hace este proyecto?](#-qué-hace-este-proyecto)
- [Arquitectura del Sistema](#️-arquitectura-del-sistema)
- [Inicio Rápido](#-inicio-rápido)
- [Notebooks de Análisis](#-notebooks-de-análisis)
- [Decisiones Técnicas Clave](#-decisiones-técnicas-clave)
- [Estructura del Repositorio](#-estructura-del-repositorio)
- [Nomenclatura de Artifacts](#-nomenclatura-de-artifacts)
  - [Formato General](#formato-general)
  - [Prefijos de Enfoque](#prefijos-de-enfoque)
  - [Categorías de Artifacts](#categorías-de-artifacts)
  - [Capas de Datos (LAYER)](#capas-de-datos-layer)
  - [Ejemplos por Notebook](#ejemplos-completos-por-notebook)
- [Sistema de Validación Automática](#️-sistema-de-validación-automática)
- [Pipeline de Ejecución](#-pipeline-de-ejecución)
- [Resultados y Métricas](#-resultados-y-métricas)
- [Documentación Completa](#-documentación-completa)
- [Desarrollo](#-desarrollo)
- [Licencia](#-licencia)

---

## 🎯 ¿Qué hace este proyecto?

Este proyecto implementa un **pipeline completo de análisis de sentimiento** en posts de Reddit, comparando dos enfoques:

1. **Modelo Baseline:** TF-IDF vectorization (5,000 features) → 98.47% accuracy en dataset balanceado (50k posts)
2. **Modelo Enriquecido:** TF-IDF (10,000 features) + 37 features ontológicas (RRO) → 68.50% accuracy en dataset real desbalanceado (versión previa amplia ~733k posts; la versión SILVER depurada actual tiene 35,855 posts)

### Problema de Investigación

**¿El enriquecimiento ontológico mejora la clasificación de sentimientos en redes sociales?**

**Respuesta actual:** ⚠️ **No en la implementación actual**. El modelo enriquecido sufre degradación (-29.97% accuracy) debido a:
- Desbalance severo de clases (68.5% negativos vs 31.5% positivos)
- Posible ruido en features ontológicas
- Dataset 14.6x más grande que baseline (generalización vs overfitting)

Ver [Comparación de Modelos](Documents/Technical/models-comparison.md) para análisis completo.

---

## 🏗️ Arquitectura del Sistema

### Diagrama de Contexto (C4 Nivel 1)

```mermaid
C4Context
    title Sistema de Análisis de Sentimiento en Reddit

    Person(researcher, "Investigador", "Analiza sentimientos en Reddit")
    System(sentiment_sys, "Sistema de Análisis", "Pipeline automatizado de extracción a predicción")
    System_Ext(reddit, "Reddit API", "PRAW")
    System_Ext(rro, "Ontología RRO", "OWL + SHACL")

    Rel(researcher, sentiment_sys, "Ejecuta pipeline", "make, notebooks")
    Rel(sentiment_sys, reddit, "Extrae posts", "PRAW")
    Rel(sentiment_sys, rro, "Enriquece features", "RDFLib, SPARQL")
```

### Arquitectura Medallion

```mermaid
graph LR
    A[Reddit API] -->|PRAW| B[Bronze Layer]
  B -->|Polars<br/>Limpieza| C[Silver Layer<br/>35,855 posts únicos]
    C -->|RDFLib<br/>TF-IDF| D[Gold Layer<br/>10k features]
    D -->|scikit-learn| E[Modelos<br/>Baseline + Enriched]
    E --> F[Artifacts<br/>Métricas]

    style B fill:#ff9,stroke:#333,stroke-width:2px
    style C fill:#9f9,stroke:#333,stroke-width:2px
    style D fill:#99f,stroke:#333,stroke-width:2px
    style E fill:#f99,stroke:#333,stroke-width:2px
```

**Capas:**
- **Bronze:** Datos crudos por subreddit (Parquet)
- **Silver:** Dataset limpio, deduplicado, con idioma detectado (`silver.parquet`)
- **Gold:** Features enriquecidas (TF-IDF + ontología)
- **Artifacts:** Modelos entrenados + métricas JSON

Ver [Arquitectura Detallada](Documents/Architecture/architecture-overview.md) para más diagramas.

---

## 📓 Notebooks de Análisis

El proyecto incluye notebooks organizados por **enfoque** y **tipo de análisis**:

### 🔵 Baseline (BSL) - Sin Enriquecimiento Ontológico

Notebooks que usan features tradicionales (TF-IDF, embeddings estándar):

- **`BSL_EDA_slv_temporal_01.ipynb`** - Análisis temporal y de calidad del dataset SILVER
  - Métricas posteriores a deduplicación (35,855 posts únicos)
  - Evolución y validaciones de integridad (unicidad, nulos, schema)

- **`BSL_ML_gld_tfidf_lr_01.ipynb`** - Baseline TF-IDF + Logistic Regression ⭐
  - **Accuracy:** 87.31% (test, calibrado)
  - **F1-macro:** 0.504 (test, calibrado)
  - **F1-weighted:** 0.834 (test, calibrado)
  - **Modelo calibrado:** CalibratedClassifierCV con Platt scaling
  - **Class weights:** `'balanced'` (auto-calculado por sklearn)
  - Modelo de referencia para comparación con ontología

- **`BSL_DL_slv_xlm_roberta_01.ipynb`** - XLM-RoBERTa sobre silver
  - Transformer multilingüe sin features ontológicas

- **`BSL_DL_gld_xlm_roberta_01.ipynb`** - XLM-RoBERTa sobre gold
  - Deep learning sobre datos gold (sin ontología)

### 🟢 Enriched (ENR) - Con Enriquecimiento Ontológico

Notebooks que incorporan features semánticas de la ontología RRO:

- **`ENR_ML_gld_tfidf_lr_01.ipynb`** - TF-IDF + LR + Ontología ⭐⭐⭐
  - **37 features ontológicas:** Conceptos de dominio, modificadores de polaridad, emociones
  - **F1-macro:** 0.481 (**+59% mejora vs baseline**)
  - **Accuracy:** 78.31% (trade-off aceptable)
  - Demuestra impacto del enriquecimiento semántico

- **`ENR_VIZ_gld_ontology_01.ipynb`** - Visualización RRO Ontology
  - Jerarquía de clases OWL, propiedades, conceptos SKOS
  - Grafos interactivos para documentación de tesis

**Nomenclatura:** `{BSL|ENR}_{TIPO}_{LAYER}_{MODELO}_{SEQ}.ipynb`
- **ENFOQUE:** BSL (Baseline) | ENR (Enriched)
- **TIPO:** EDA | ML | DL | VIZ
- **LAYER:** slv (silver) | gld (gold)

Ver [`notebooks/INDEX.md`](notebooks/INDEX.md) para documentación completa de cada notebook.

---

## 🔧 Decisiones Técnicas Clave

### Class Weight Balancing en Baseline

**Decisión:** Usar `class_weight='balanced'` en LogisticRegression en lugar de pesos manuales.

**Justificación científica:**

1. **Reproducibilidad:** sklearn calcula automáticamente pesos óptimos usando la fórmula estándar:

   $$w_i = \frac{n_{samples}}{n_{classes} \times n_{samples\_i}}$$

2. **Ventajas sobre pesos manuales:**
   - ✅ Método estándar documentado en literatura científica (Pedregosa et al., 2011)
   - ✅ Automático y consistente: se adapta si cambian los datos
   - ✅ Trazabilidad completa: fórmula conocida y citada
   - ✅ Defendible en publicaciones académicas

3. **Resultados con calibración (Platt scaling):**
   ```
   Test Accuracy:    87.31% (Original sin calibrar: 84.83%, Δ +2.48%)
   Test F1-Macro:    50.36% (Original sin calibrar: 59.90%, Δ -9.54%)
   Test F1-Weighted: 83.38% (Original sin calibrar: 85.08%, Δ -1.69%)
   Precision macro:  91%    (Alta confiabilidad en predicciones)
   ```

4. **Trade-off calibración:**
   - **Ganancia:** +2.48% accuracy, +25% precision (91% macro) → Predicciones más confiables
   - **Costo:** -9.54% F1-macro → Modelo más conservador en clases minoritarias
   - **Interpretación:** El modelo calibrado prioriza **confianza sobre cobertura** (menos falsos positivos)

5. **Aplicabilidad en tesis:**
   - Método reproducible por otros investigadores
   - Base sólida para comparación BSL vs ENR
   - Probabilidades calibradas útiles para umbrales de confianza en producción

**Referencias:**
- Pedregosa, F. et al. (2011). Scikit-learn: Machine Learning in Python. JMLR 12, pp. 2825-2830.
- Platt, J. (1999). Probabilistic Outputs for Support Vector Machines.

Ver implementación completa en: [`notebooks/BSL_ML_gld_tfidf_lr_01.ipynb`](notebooks/BSL_ML_gld_tfidf_lr_01.ipynb) (Celda 3: entrenamiento, Celda 6: calibración y métricas detalladas)

---

## 📂 Estructura del Repositorio

```
tesis-analisis-sentimantal-reddit-v2/
├── README.md                 # Este archivo
├── requirements.txt          # Dependencias Python
├── Makefile                 # Comandos de automatización
├── data/
│   ├── bronze/              # Datos crudos (inglés, esquema fijo)
│   ├── silver/              # Datos limpios (español)
│   ├── gold/                # Features A y B
│   └── reports/             # Métricas y predicciones
├── notebooks/                       # Notebooks de análisis y ML
│   ├── INDEX.md                    # Índice completo de notebooks
│   ├── BSL_EDA_slv_temporal_01.ipynb     # EDA temporal silver
│   ├── BSL_ML_gld_tfidf_lr_01.ipynb      # Baseline TF-IDF + LR
│   ├── BSL_DL_slv_xlm_roberta_01.ipynb   # DL XLM-RoBERTa silver
│   ├── BSL_DL_gld_xlm_roberta_01.ipynb   # DL XLM-RoBERTa gold
│   ├── ENR_ML_gld_tfidf_lr_01.ipynb      # ML enriquecido ontología
│   └── ENR_VIZ_gld_ontology_01.ipynb     # Visualización ontología
├── src/
│   ├── config.py            # Configuración central
│   ├── schemas/             # Esquemas JSON de validación
│   ├── ingest.py            # Bronze: ingesta desde Reddit
│   ├── silver.py            # Silver: limpieza y renombrado
│   ├── gold_features.py     # Gold: generación de features
│   ├── predict_A.py         # Predicciones modelo A
│   ├── predict_B.py         # Predicciones modelo B
│   ├── metrics_ab.py        # Comparación A vs B
│   └── ontology/diccionarios/  # Vocabularios ES/EN
└── models/                  # Modelos entrenados (.pkl)
```

## 🚀 Inicio Rápido
### 🔄 Revisión de Dataset (Nov 2025)

Tras la instrumentación de validaciones de ingesta y la corrección de un bug que generaba duplicados exactos y reintroducía registros al unir tablas auxiliares, el dataset SILVER pasó de ~733k filas (con >95% redundancia por repeticiones de `id`) a **35,855 filas únicas**. Principales métricas actuales:

| Métrica | Valor Actual | Nota |
|---------|--------------|------|
| Filas (SILVER) | 35,855 | Antes: 733,607 (inflado por duplicados) |
| Columnas | 88 | Se removieron campos transitorios no usados en modelado |
| Duplicación por `id` | 0% | Invariante validada por script y notebook |
| Nulls críticos | 0 | Columnas clave sin valores perdidos |
| `puntaje` (mean) | ≈1022.4 | Distribución con heavy tail |
| `total_comentarios` (mean) | ≈80.8 | Alta varianza |
| `ratio_upvotes` (mean) | ≈0.81 | Sesgo hacia posts aceptados |

Para reproducir validaciones: ver notebook `BSL_EDA_slv_temporal_01.ipynb` (sección checklist final) y script de pruebas de deduplicación (pendiente de incorporación en CI).

Impacto de la depuración:
- ✅ Reducción drástica de volumen redundante → menor I/O y memoria
- ✅ Métricas más representativas del comportamiento real
- ✅ Base limpia para regenerar GOLD y reentrenar modelos

Siguientes pasos sugeridos:
1. Regenerar capa GOLD con este SILVER depurado
2. Reentrenar baseline y modelo enriquecido para métricas comparables
3. Añadir test automático en CI que valide unicidad por `id` antes de publicar artifacts
4. Documentar cambio en `Documents/Technical/dataset-silver-eda.md` (actualizar dimensiones y métricas)


### Requisitos
- **Python:** 3.12+
- **RAM:** 8 GB mínimo (16 GB recomendado)
- **Disco:** 10 GB libres
- **OS:** macOS / Linux / Windows WSL2

### Instalación

```bash
# 1. Clonar repositorio
git clone https://github.com/feliperosero/analisis_sentimental_reddit.git
cd tesis-analisis-sentimantal-reddit-v2

# 2. Crear virtual environment
python3.12 -m venv .venv
source .venv/bin/activate  # macOS/Linux

# 3. Instalar dependencias
pip install --upgrade pip
pip install -r requirements.txt

# 4. Configurar credenciales Reddit
cp .env.example .env
# Editar .env con tus credenciales (ver https://www.reddit.com/prefs/apps)

# 5. Validar setup
make validate-setup
```

### Ejecución del Pipeline

```bash
# Pipeline completo (todas las fases)
make all_once  # ~60-90 minutos

# O paso por paso:
make ingest      # Extraer posts de Reddit → Bronze
make silver      # Limpiar y optimizar → Silver
make features    # Enriquecimiento ontológico → Gold
make predict     # Entrenar modelos baseline + enriched
make metrics     # Comparar A vs B y generar reportes
```

Ver [Deployment Guide](Documents/Operations/deployment.md) para configuración avanzada.

---

## 📦 Nomenclatura de Artifacts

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
| **slv** | **Silver** | Datos limpios intermedios | - Limpieza básica aplicada<br>- Sin duplicados ni nulos críticos<br>- Formato estandarizado<br>- ❌ Sin features enriquecidas<br>- ❌ Sin splits definidos | `/data/silver/` |
| **gld** | **Gold** | Datos listos para producción | - Procesamiento completo<br>- Features enriquecidas (si aplica)<br>- Splits train/val/test definidos<br>- ✅ Listo para modelado | `/data/gold/` |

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
- 📦 **Guía en artifacts:** [`artifacts/NOMENCLATURA_README.md`](artifacts/NOMENCLATURA_README.md)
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

- ✅ **Nomenclatura de notebooks** - Formato `ENFOQUE_TIPO_LAYER_MODELO_SEQ.ipynb`
- ✅ **Nomenclatura de artifacts** - Formato `ENFOQUE_CATEGORIA_LAYER_NOMBRE_VERSION.ext`
- ✅ **Bloqueo de nombres legacy** - Previene `tfidf_vectorizer.joblib`, etc.
- ✅ **Formateo de código (Black)** - Código Python limpio
- ✅ **Linting (flake8)** - Sin errores de estilo
- ✅ **Ordenamiento de imports (isort)** - Imports organizados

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

- ✅ Nomenclatura de archivos modificados
- ✅ Bloqueo de nombres legacy
- ✅ Formateo y linting de código

Ver documentación completa: [`Documents/Operations/validation-system.md`](Documents/Operations/validation-system.md)

---
