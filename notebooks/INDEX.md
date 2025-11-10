# 📓 Índice de Notebooks

**Convención de nomenclatura:** `{ENFOQUE}_{TIPO}_{LAYER}_{MODELO}_{SEQ}.ipynb`

- **ENFOQUE:** `BSL` (Baseline) | `ENR` (Enriched with ontology)
- **TIPO:** `EDA` (Exploratory Data Analysis) | `ML` (Machine Learning) | `DL` (Deep Learning) | `VIZ` (Visualization)
- **LAYER:** `slv` (silver) | `gld` (gold)
- **MODELO:** Técnica/algoritmo específico
- **SEQ:** Secuencia numérica

---

## 🔵 Baseline (BSL) - Sin Enriquecimiento Ontológico

### 📊 EDA - Exploratory Data Analysis

#### `BSL_EDA_slv_temporal_01.ipynb`
**Análisis Temporal del Dataset Silver**

- **Objetivo:** Analizar evolución temporal del dataset silver
- **Contenido:**
  - Crecimiento de posts por subreddit a lo largo del tiempo
  - Distribución temporal de datos
  - Insights de recolección de datos
  - Calidad y consistencia del dataset
- **Dataset:** Silver layer (733,218 posts, 129 columnas)
- **Tecnologías:** Pandas, Polars, Matplotlib, Seaborn
- **Estado:** ✅ Validado
- **Última ejecución:** Septiembre 2025

---

### 🤖 ML - Machine Learning (Modelos Clásicos)

#### `BSL_ML_gld_tfidf_lr_01.ipynb`
**Baseline: TF-IDF + Logistic Regression**

- **Objetivo:** Establecer baseline de referencia para análisis de sentimientos
- **Pipeline:**
  1. Carga y limpieza de datos silver
  2. Vectorización TF-IDF (título + texto)
  3. Entrenamiento Logistic Regression
  4. Evaluación y métricas
  5. Guardado de modelo y artefactos
- **Features:** TF-IDF con vocabulario de 20,000 términos
- **Dataset:** Gold layer derivado de silver
- **Resultados:**
  - Train Accuracy: 88.09%
  - Test Accuracy: 82.98%
  - F1-macro Test: **0.302** ⚠️ (bajo por desbalance de clases)
  - Overfitting Score: 0.051 (bajo)
- **Artefactos generados:**
  - `artifacts/metrics_baseline.json`
  - `artifacts/tfidf_vectorizer_baseline.joblib`
  - Modelos archivados en `Deprecated/Artifacts_Legacy/Modelos_Baseline/`
- **Tecnologías:** Pandas, scikit-learn, Joblib
- **Estado:** ✅ Validado
- **Nota:** Baseline de referencia para comparar con ENR_ML_gld_tfidf_lr_01

---

### 🧠 DL - Deep Learning

#### `BSL_DL_slv_xlm_roberta_01.ipynb`
**XLM-RoBERTa sobre Silver (Sin Ontología)**

- **Objetivo:** Análisis de sentimientos con transformer multilingüe
- **Modelo:** XLM-RoBERTa-base
- **Features:** Embeddings del transformer (sin features ontológicas)
- **Dataset:** Silver layer (texto crudo)
- **Configuración:**
  - Detección de idioma (ES/EN)
  - Preparación de labels (neg=0, neu=1, pos=2)
  - Class weights para balanceo
- **Artefactos:**
  - `artifacts/label_map.json`
  - `artifacts/class_weights.json`
- **Tecnologías:** PyTorch, Transformers, PyTorch Lightning
- **Estado:** ✅ Validado
- **Nota:** Checkpoints en `artifacts/checkpoints/` (directorio actualmente vacío)

---

#### `BSL_DL_gld_xlm_roberta_01.ipynb`
**XLM-RoBERTa sobre Gold (Sin Ontología)**

- **Objetivo:** Análisis de sentimientos con transformer sobre datos gold
- **Modelo:** XLM-RoBERTa-base
- **Features:** Embeddings del transformer (sin enriquecimiento ontológico)
- **Dataset:** Gold layer (1,102 posts con features procesadas)
- **Diferencia con BSL_DL_slv_xlm_roberta_01:**
  - Opera sobre gold layer (datos más curados)
  - No usa features ontológicas (por eso es BSL, no ENR)
- **Tecnologías:** PyTorch, Transformers
- **Estado:** ✅ Validado
- **Nota:** Importante distinguir: usa gold layer pero SIN ontología (baseline)

---

## 🟢 Enriched (ENR) - Con Enriquecimiento Ontológico

### 🤖 ML - Machine Learning (con Features Semánticas)

#### `ENR_ML_gld_tfidf_lr_01.ipynb`
**TF-IDF + Logistic Regression + Ontología RRO** ⭐

- **Objetivo:** Demostrar mejora con enriquecimiento ontológico
- **Pipeline Enriquecido:**
  1. Integración ontológica completa (rr-core.ttl + módulos)
  2. Extracción de 37 features semánticas
  3. Validación SHACL
  4. Pipeline híbrido: TF-IDF + features ontológicas
  5. Comparación científica con baseline
- **Features:**
  - **TF-IDF:** Vocabulario tradicional
  - **Ontológicas (37):**
    - Conceptos de dominio (`rrdom:*`): IA, Tecnología, Futurología
    - Modificadores de sentimiento (`rrsent:*`): Intensificador, Negación, Atenuador
    - Emociones: Miedo, Esperanza, Entusiasmo, Escepticismo
    - Contexto semántico
- **Dataset:** Gold layer enriquecido (1,102 posts)
- **Resultados:**
  - Validation Accuracy: 78.18%
  - Test Accuracy: 78.31%
  - F1-macro Test: **0.481** ✅ (**+59% vs baseline**)
  - F1-weighted Test: 0.746
- **Comparación con BSL_ML_gld_tfidf_lr_01:**
  - ✅ Mejora F1-macro: +59% (0.302 → 0.481)
  - ⚠️ Trade-off: Accuracy ligeramente menor (82.98% → 78.31%)
  - ✅ Mejor balance entre clases
- **Artefactos generados:**
  - `artifacts/metrics_enriched.json`
  - `artifacts/enriched_vs_baseline_comparison.json`
  - `artifacts/scientific_diagnosis_enriched_vs_baseline.json`
  - `artifacts/model_lr_enriched.joblib`
  - `artifacts/enriched_feature_extractor.joblib`
  - `artifacts/ontology_enricher.joblib`
  - `artifacts/pipeline_enriched.joblib`
- **Ontología:** RRO (Reddit Research Ontology)
- **Tecnologías:** Pandas, scikit-learn, RDFLib, OWLReady2, pyshacl
- **Estado:** ✅ Validado
- **Hipótesis validada:** ✅ Features ontológicas mejoran clasificación de sentimientos

---

### 📈 VIZ - Visualización y Análisis

#### `ENR_VIZ_gld_ontology_01.ipynb`
**Visualización de la Ontología RRO**

- **Objetivo:** Visualizar y analizar estructura de la ontología RRO
- **Contenido:**
  1. Carga de ontología RRO (rr-core.ttl + módulos)
  2. Estadísticas generales (clases OWL, propiedades, conceptos SKOS)
  3. Jerarquía de clases OWL
  4. Análisis de propiedades (Object & Data Properties)
  5. Grafo interactivo completo
  6. Análisis de conceptos SKOS
  7. Resumen de métricas y exportación
- **Archivos de ontología:**
  - `Documents/Ontology/rr-core.ttl`
  - `Documents/Ontology/modules/rr-sentiment.ttl`
  - `Documents/Ontology/modules/rr-domain.ttl`
  - `Documents/Ontology/modules/rr-shapes.ttl`
- **Visualizaciones:**
  - Gráficos de barras (estadísticas)
  - Jerarquía de clases (NetworkX + Matplotlib)
  - Grafo interactivo (Plotly)
  - Tablas de propiedades
- **Exportaciones:**
  - `outputs/ontology_viz/ontology_summary.json`
  - `outputs/ontology_viz/skos_concepts.csv`
  - Gráficos PNG/HTML
- **Tecnologías:** RDFLib, NetworkX, Plotly, Matplotlib
- **Estado:** ✅ Validado
- **Uso:** Documentación visual para tesis (figuras y tablas)

---

## 📊 Comparación BSL vs ENR

### Mismo Modelo, Diferente Enfoque

| Notebook | Enfoque | Modelo | Features | F1-macro | Accuracy |
|----------|---------|--------|----------|----------|----------|
| `BSL_ML_gld_tfidf_lr_01.ipynb` | Baseline | LR | TF-IDF (20k) | 0.302 | 82.98% |
| `ENR_ML_gld_tfidf_lr_01.ipynb` | Enriched | LR | TF-IDF + 37 ontológicas | **0.481** ✅ | 78.31% |
| **Mejora** | - | - | +37 features | **+59%** | -5.6% |

**Conclusión:** El enriquecimiento ontológico mejora significativamente el balance entre clases (F1-macro) con un trade-off aceptable en accuracy.

---

## 🚀 Notebooks Futuros Planeados

### Baseline (BSL)
```
BSL_ML_gld_svm_01.ipynb              # SVM baseline
BSL_ML_gld_random_forest_01.ipynb    # Random Forest
BSL_DL_slv_bert_base_01.ipynb        # BERT base
BSL_EDA_slv_sentiment_dist_01.ipynb  # Distribución sentimientos
```

### Enriched (ENR)
```
ENR_ML_gld_svm_01.ipynb              # SVM + features ontológicas
ENR_DL_gld_bert_ontology_01.ipynb    # BERT + ontología
ENR_FE_gld_semantic_features_01.ipynb # Feature engineering semántico
ENR_VIZ_gld_coverage_analysis_01.ipynb # Análisis cobertura ontológica
```

---

## 📁 Estructura de Directorios

```
notebooks/
├── INDEX.md                          # Este archivo
├── EJECUCION_COMPLETADA.md          # Log de ejecuciones
├── ONTOLOGY_VIZ_README.md           # Guía de visualización ontológica
├── BSL_EDA_slv_temporal_01.ipynb    # ┐
├── BSL_ML_gld_tfidf_lr_01.ipynb     # │ Baseline
├── BSL_DL_slv_xlm_roberta_01.ipynb  # │ (sin ontología)
├── BSL_DL_gld_xlm_roberta_01.ipynb  # ┘
├── ENR_ML_gld_tfidf_lr_01.ipynb     # ┐ Enriched
└── ENR_VIZ_gld_ontology_01.ipynb    # ┘ (con ontología)
```

---

## 🔗 Referencias Cruzadas

### Documentación
- **Arquitectura:** `Documents/Architecture/ARQUITECTURA_Y_ENRIQUECIMIENTO_ONTOLOGICO.md`
- **Comparación de Modelos:** `Documents/Technical/models-comparison.md`
- **Dataset Silver EDA:** `Documents/Technical/dataset-silver-eda.md`
- **Troubleshooting:** `Documents/Operations/TROUBLESHOOTING_TERMINAL.md`

### Artifacts
- **README de Artifacts:** `artifacts/README.md`
- **Métricas Baseline:** `artifacts/metrics_baseline.json`
- **Métricas Enriched:** `artifacts/metrics_enriched.json`
- **Comparación:** `artifacts/enriched_vs_baseline_comparison.json`

---

## 📝 Convenciones

### Orden Recomendado de Ejecución

**Para entender el proyecto:**
1. `BSL_EDA_slv_temporal_01.ipynb` - Entender el dataset
2. `BSL_ML_gld_tfidf_lr_01.ipynb` - Baseline de referencia
3. `ENR_VIZ_gld_ontology_01.ipynb` - Visualizar ontología
4. `ENR_ML_gld_tfidf_lr_01.ipynb` - Modelo enriquecido
5. Comparar BSL vs ENR usando `Documents/Technical/models-comparison.md`

**Para reproducir experimentos:**
1. Configurar entorno: `make validate`
2. Ejecutar notebooks en orden secuencial
3. Verificar artefactos en `artifacts/`

### Estados de Notebooks

- ✅ **Validado:** Ejecutado completamente, resultados verificados
- ⚠️ **En desarrollo:** En proceso de desarrollo/mejora
- ❌ **Deprecated:** Archivado, no usar

### Nomenclatura de Versiones

- `_01.ipynb` - Primera versión
- `_02.ipynb` - Segunda versión (iteración/mejora)
- `_final.ipynb` - Versión final definitiva (evitar usar, preferir secuencia)

---

## 🎓 Uso para Tesis

### Notebooks Principales para Citar

1. **BSL_ML_gld_tfidf_lr_01** - Baseline TF-IDF (Capítulo 4.2)
2. **ENR_ML_gld_tfidf_lr_01** - Modelo enriquecido (Capítulo 4.3)
3. **ENR_VIZ_gld_ontology_01** - Figuras de ontología (Capítulo 3.2)

### Figuras Exportadas

- Temporal growth: `BSL_EDA_slv_temporal_01.ipynb`
- Ontology structure: `ENR_VIZ_gld_ontology_01.ipynb`
- Model comparison: Ver `Documents/Technical/models-comparison.md`

---

**Última actualización:** 3 de Noviembre, 2025
**Mantenido por:** Felipe Rosero - Tesis USFQ
**Nomenclatura:** `{BSL|ENR}_{TIPO}_{LAYER}_{MODELO}_{SEQ}.ipynb`
