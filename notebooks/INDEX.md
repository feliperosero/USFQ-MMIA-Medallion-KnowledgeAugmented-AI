# Índice de Notebooks

**Convención de nomenclatura:** `{ENFOQUE}_{TIPO}_{LAYER}_{MODELO}_{SEQ}.ipynb`

- **ENFOQUE:** `BSL` (Baseline) | `ENR` (Enriched with ontology)
- **TIPO:** `EDA` (Exploratory Data Analysis) | `ML` (Machine Learning) | `DL` (Deep Learning) | `VIZ` (Visualization)
- **LAYER:** `slv` (silver) | `gld` (gold)
- **MODELO:** Técnica/algoritmo específico
- **SEQ:** Secuencia numérica

---

## Baseline (BSL) - Sin Enriquecimiento Ontológico

### EDA - Exploratory Data Analysis

#### `BSL_EDA_slv_temporal_01.ipynb`
**Análisis Temporal del Dataset Silver**

- **Objetivo:** Analizar evolución temporal del dataset silver
- **Contenido:**
  - Crecimiento de posts por subreddit a lo largo del tiempo
  - Distribución temporal de datos
  - Insights de recolección de datos
  - Calidad y consistencia del dataset
- **Dataset:** Silver layer (35,855 posts, 88 columnas)
- **Tecnologías:** Pandas, Polars, Matplotlib, Seaborn
- **Estado:** Validado
- **Última ejecución:** Septiembre 2025

---

### ML - Machine Learning (Modelos Clásicos)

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
- **Resultados:** ver `artifacts/BSL/metrics/BSL_metric_gld_performance_v01.json`.
- **Artefactos generados:**
  - `artifacts/BSL/metrics/BSL_metric_gld_performance_v01.json`
  - `artifacts/BSL/vectorizers/BSL_vec_gld_tfidf_v01.joblib`
- **Tecnologías:** Pandas, scikit-learn, Joblib
- **Estado:** ✅ Validado
- **Nota:** Baseline de referencia para comparar con ENR_ML_gld_tfidf_lr_01

---

### DL - Deep Learning

#### `BSL_DL_gld_bilstm_01.ipynb`
**Bidirectional LSTM Baseline (Sin Ontología)**

- **Objetivo:** Establecer baseline de redes recurrentes para análisis de sentimientos
- **Modelo:** BiLSTM (Bidirectional LSTM)
- **Features:** Embeddings entrenados desde cero (300-dim)
- **Dataset:** Silver layer filtrado a posts etiquetados (1,614 posts)
- **Split:** Compartido con notebooks ML (GEN_split_gld_reddit_indices_v01.joblib)
- **Arquitectura:**
  - Embedding layer: 300-dim (vocab ~20K tokens)
  - BiLSTM: hidden_dim=128, bidirectional (output 256-dim)
  - Dense: 256 → 128 → 3 classes
  - Dropout: 0.3
- **Configuración:**
  - Epochs: 20 (early stopping patience=5)
  - Batch size: 32
  - Learning rate: 0.001
  - Optimizer: Adam
  - Class weights: Balanced
  - Reproducibilidad: Seed 42
- **Artefactos generados:**
  - `artifacts/BSL/models/BSL_model_gld_bilstm_01.pt`
  - `artifacts/BSL/models/BSL_vocab_gld_bilstm_01.pkl`
  - `artifacts/BSL/metrics/BSL_metric_gld_bilstm_01.json`
  - `outputs/metrics_bsl_bilstm/` (figuras)
- **Tecnologías:** PyTorch, NLTK
- **Estado:** ✅ Validado
- **Nota:** Baseline recurrente para comparar con ENR_DL_gld_bilstm_01

#### `BSL_DL_gld_cnn1d_02.ipynb`
**CNN 1D Baseline (Sin Ontología)**

- **Objetivo:** Establecer baseline de redes convolucionales para análisis de sentimientos
- **Modelo:** CNN 1D multi-kernel (Kim 2014)
- **Features:** Embeddings entrenados desde cero (300-dim)
- **Dataset:** Silver layer filtrado a posts etiquetados (1,614 posts)
- **Split:** Compartido con notebooks ML
- **Arquitectura:**
  - Embedding layer: 300-dim (vocab ~20K tokens)
  - Parallel Conv1D: kernel_sizes=[3, 4, 5], 128 filters each
  - Max pooling 1D
  - Concatenate → 384-dim
  - Dense: 384 → 128 → 3 classes
  - Dropout: 0.5
- **Configuración:**
  - Epochs: 20 (early stopping patience=5)
  - Batch size: 32
  - Learning rate: 0.001
  - Optimizer: Adam
  - Class weights: Balanced
  - Max sequence length: Percentil 95
- **Referencia:** Kim (2014) - "Convolutional Neural Networks for Sentence Classification"
- **Artefactos generados:**
  - `artifacts/BSL/models/BSL_model_gld_cnn1d_02.pt`
  - `artifacts/BSL/models/BSL_vocab_gld_cnn1d_02.pkl`
  - `artifacts/BSL/metrics/BSL_metric_gld_cnn1d_02.json`
  - `outputs/metrics_bsl_cnn1d/` (figuras)
- **Tecnologías:** PyTorch, NLTK
- **Estado:** 🔄 Pendiente de ejecución
- **Nota:** CNN más rápido que BiLSTM, baseline para comparar con ENR_DL_gld_cnn1d_02

#### `BSL_DL_gld_xlmroberta_01.ipynb`
**XLM-RoBERTa Baseline (Sin Ontología)**

- **Objetivo:** Establecer baseline de transformers multilingües para análisis de sentimientos
- **Modelo:** `xlm-roberta-base` (270M parámetros)
- **Features:** Embeddings del transformer (768 dims CLS token, sin enriquecimiento ontológico)
- **Dataset:** Gold labels v02 (1,102 posts etiquetados manualmente)
- **Split:** Compartido con notebooks ML (GEN_split_gld_reddit_indices_v01.joblib)
- **Arquitectura:**
  - Tokenización: XLMRobertaTokenizer (max_length=512)
  - Modelo: XLMRobertaClassifier wrapper (src/models/xlmroberta_base.py)
  - Entrenamiento: Hugging Face Trainer con barras de progreso
  - Class weights: Balanced para imbalance de clases
- **Configuración de entrenamiento:**
  - Epochs: 5
  - Batch size: 16
  - Learning rate: 2e-5
  - Warmup ratio: 0.1
  - Mixed precision: fp16 (GPU H200)
  - Early stopping: patience=3
  - Reproducibilidad: Seed 42, deterministic mode
- **Módulos utilizados:**
  - `src/models/xlmroberta_base.py`: Wrapper del modelo
  - `src/training/dl_trainer.py`: Trainer con progress callbacks
  - `src/evaluation/dl_metrics.py`: Métricas comprehensivas
- **Artefactos generados:**
  - `BSL_DL_gld_xlmroberta_01_model/`: Checkpoint del modelo entrenado
  - `BSL_DL_gld_xlmroberta_01_metrics.json`: Métricas de test (accuracy, F1-macro, F1-weighted, per-class F1)
  - `BSL_DL_gld_xlmroberta_01_metadata.json`: Metadata del experimento
  - `BSL_DL_gld_xlmroberta_01_confusion_matrix.png`: Matriz de confusión normalizada
  - `BSL_DL_gld_xlmroberta_01_training_history.png`: Histórico de loss y F1
- **Tecnologías:** PyTorch, Transformers, Hugging Face Datasets, Accelerate
- **Hardware:** GPU H200 (CUDA, 80GB VRAM)
- **Estado:** ✅ Validado
- **Nota:** Baseline de referencia para comparar con ENR_DL_gld_xlmroberta_ontology_01

---

## Enriched (ENR) - Con Enriquecimiento Ontológico

### ML - Machine Learning (con Features Semánticas)

#### `ENR_ML_gld_tfidf_lr_01.ipynb`
**TF-IDF + Logistic Regression + Ontología RRO**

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
- **Resultados:** ver `artifacts/ENR/metrics/ENR_metric_gld_performance_v01.json`.
- **Comparación con BSL_ML_gld_tfidf_lr_01:** consultar `artifacts/CMP/metrics/` si está disponible.
- **Artefactos generados:**
  - `artifacts/metrics_enriched.json`
  - `artifacts/enriched_vs_baseline_comparison.json`
  - `artifacts/scientific_diagnosis_enriched_vs_baseline.json`
  - `artifacts/model_lr_enriched.joblib`
  - `artifacts/enriched_feature_extractor.joblib`
  - `artifacts/ontology_enricher.joblib`
  - `artifacts/pipeline_enriched.joblib`
- **Ontología:** RRO (Reddit Research Ontology)
- **Módulo de enriquecimiento:** `src/ontology/enricher.py` (OntologyEnricher reusable)
- **Tecnologías:** Pandas, scikit-learn, RDFLib, OWLReady2, pyshacl
- **Estado:** ✅ Validado
- **Actualización:** Refactorizado para usar OntologyEnricher desde src/ (modular)
- **Hipótesis validada:** ✅ Features ontológicas mejoran clasificación de sentimientos

---

### DL - Deep Learning (con Fusión Semántica)

#### `ENR_DL_gld_bilstm_01.ipynb`
**Bidirectional LSTM + Ontología (37 Features)**

- **Objetivo:** Combinar capacidad secuencial de BiLSTM con knowledge semántico ontológico
- **Modelo:** BiLSTM + Features Ontológicas (fusión híbrida)
- **Features:**
  - **BiLSTM:** Embeddings 300-dim → BiLSTM (256-dim output)
  - **Ontológicas:** 37 features semánticas de RRO (Top 9 seleccionadas)
- **Arquitectura de Fusión:**
  ```
  Text → Embedding (300) → BiLSTM (256) ┐
                                         ├→ Concat (256 + 9 = 265)
  Ontology Features (9) ────────────────┘
                        ↓
           Dense (265 → 128) → ReLU → Dropout (0.3)
                        ↓
              Dense (128 → 3) → Softmax
  ```
- **Dataset:** Gold enriched (1,614 posts + 9 features ontológicas)
- **Split:** Compartido (gold dataset integrado)
- **Configuración:**
  - Epochs: 20 (early stopping patience=5)
  - Batch size: 32
  - Learning rate: 0.001
  - Optimizer: Adam
  - Dropout: 0.3
  - Class weights: Balanced
- **Top 9 Features Ontológicas:**
  1. ont_total_negativo_mentions (F=51.99)
  2. ont_InteligenciaArtificial_Negativo (F=42.02)
  3. ont_domain_density (F=38.66)
  4. ont_Robot_Negativo (F=8.55)
  5. ont_total_positivo_mentions (F=6.78)
  6. ont_InteligenciaArtificial_Neutro (F=6.52)
  7. ont_Datos_Negativo (F=5.84)
  8. ont_Innovacion_Neutro (F=4.52)
  9. ont_Automatizacion_Negativo (F=3.31)
- **Artefactos generados:**
  - `artifacts/ENR/models/ENR_model_gld_bilstm_01.pt`
  - `artifacts/ENR/models/ENR_vocab_gld_bilstm_01.pkl`
  - `artifacts/ENR/metrics/ENR_metric_gld_bilstm_01.json`
  - `outputs/metrics_enr_bilstm/` (figuras)
- **Tecnologías:** PyTorch, NLTK, RDFLib
- **Estado:** ✅ Validado
- **Comparación:** Evaluar mejora sobre BSL_DL_gld_bilstm_01
- **Hipótesis:** Fusión semántica mejora detección de sentimientos

#### `ENR_DL_gld_cnn1d_02.ipynb`
**CNN 1D + Ontología (9 Features)**

- **Objetivo:** Combinar n-gramas locales de CNN con knowledge semántico ontológico
- **Modelo:** CNN 1D multi-kernel + Features Ontológicas
- **Features:**
  - **CNN:** 3 kernels (3,4,5) × 128 filters = 384-dim
  - **Ontológicas:** Top 9 features (ANOVA p<0.05)
- **Arquitectura de Fusión:**
  ```
  Text → Embedding (300) → Conv1D kernels [3,4,5] → MaxPool → Concat (384) ┐
                                                                             ├→ Concat (384 + 9 = 393)
  Ontology Features (9) ──────────────────────────────────────────────────┘
                               ↓
              Dense (393 → 128) → ReLU → Dropout (0.5)
                               ↓
                 Dense (128 → 3) → Softmax
  ```
- **Dataset:** Gold enriched (1,614 posts + 9 features ontológicas)
- **Split:** Compartido (gold dataset integrado)
- **Configuración:**
  - Epochs: 20 (early stopping patience=5)
  - Batch size: 32
  - Learning rate: 0.001
  - Optimizer: Adam
  - Kernel sizes: [3, 4, 5]
  - Num filters: 128 per kernel
  - Dropout: 0.5
  - Class weights: Balanced
- **Referencia:** Kim (2014) + Zhang & Wallace (2017)
- **Artefactos generados:**
  - `artifacts/ENR/models/ENR_model_gld_cnn1d_02.pt`
  - `artifacts/ENR/models/ENR_vocab_gld_cnn1d_02.pkl`
  - `artifacts/ENR/metrics/ENR_metric_gld_cnn1d_02.json`
  - `outputs/metrics_enr_cnn1d/` (figuras)
- **Tecnologías:** PyTorch, NLTK
- **Estado:** 🔄 Pendiente de ejecución
- **Comparación:** Evaluar mejora sobre BSL_DL_gld_cnn1d_02
- **Ventaja:** Más rápido que BiLSTM con fusión semántica

#### `ENR_DL_gld_xlmroberta_ontology_01.ipynb`
**XLM-RoBERTa + Fusión Ontológica (37 Features)**

- **Objetivo:** Combinar poder de transformers con knowledge semántico ontológico
- **Modelo:** XLM-RoBERTa-Enriched (transformer + ontología en fusión híbrida)
- **Features:** 
  - **Transformer:** Embeddings XLM-RoBERTa CLS token (768 dims)
  - **Ontológicas:** 37 features semánticas de RRO
- **Arquitectura de Fusión:**
  ```
  Input Text → XLM-RoBERTa Encoder → CLS Token (768 dims)
                                           ↓
                              Concat with Ontology Features (37 dims)
                                           ↓
                                     Fused (805 dims)
                                           ↓
                      Fusion Layer: Linear(805→512) + ReLU + Dropout + LayerNorm
                                           ↓
                         Classifier: Linear(512→256) + ReLU + Linear(256→3)
                                           ↓
                                Softmax → [neg, neu, pos]
  ```
- **Dataset:** Gold labels v02 enriquecido (1,102 posts + 37 features ontológicas c/u)
- **Split:** Compartido con BSL (GEN_split_gld_reddit_indices_v01.joblib)
- **Enriquecimiento:**
  - Ontología: 4 TTL files (rr-core, rr-domain, rr-sentiment, rr-shapes)
  - Procesamiento: OntologyEnricher (src/ontology/enricher.py)
  - Features: 37 dimensiones numéricas (dominios, modificadores, emociones, counters, scores, derivadas)
- **Configuración de entrenamiento:**
  - Epochs: 5
  - Batch size: 16
  - Learning rate: 2e-5
  - Warmup ratio: 0.1
  - Mixed precision: fp16 (GPU H200)
  - Early stopping: patience=3
  - Class weights: Balanced
  - Reproducibilidad: Seed 42, deterministic mode
- **Módulos utilizados:**
  - `src/ontology/enricher.py`: Extracción de features ontológicas
  - `src/models/xlmroberta_enriched.py`: Arquitectura de fusión
  - `src/training/dl_trainer.py`: Trainer con progress callbacks
  - `src/evaluation/dl_metrics.py`: Métricas comprehensivas
- **Artefactos generados:**
  - `ENR_DL_gld_xlmroberta_ontology_01_model/`: Checkpoint del modelo fusionado
  - `ENR_DL_gld_xlmroberta_ontology_01_metrics.json`: Métricas de test
  - `ENR_DL_gld_xlmroberta_ontology_01_metadata.json`: Metadata completa
  - `ENR_DL_gld_xlmroberta_ontology_01_confusion_matrix.png`: Matriz de confusión
  - `ENR_DL_gld_xlmroberta_ontology_01_training_history.png`: Histórico de entrenamiento
- **Tecnologías:** PyTorch, Transformers, RDFLib, Hugging Face Datasets
- **Hardware:** GPU H200 (CUDA, 80GB VRAM)
- **Estado:** ✅ Validado
- **Comparación:** Evaluar mejora sobre BSL_DL_gld_xlmroberta_01 baseline
- **Hipótesis:** Fusión semántica mejora capacidad discriminativa del transformer

---

### VIZ - Visualización y Análisis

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
- **Estado:** Validado
- **Uso:** Documentación visual para tesis (figuras y tablas)

---

## Comparación BSL vs ENR

### Machine Learning: Mismo Algoritmo, Diferentes Features

| Notebook | Enfoque | Modelo | Features | F1-macro | Accuracy |
|----------|---------|--------|----------|----------|----------|
| `BSL_ML_gld_tfidf_lr_01.ipynb` | Baseline | LR | TF-IDF (20K vocab) | ver artifacts | ver artifacts |
| `ENR_ML_gld_tfidf_lr_01.ipynb` | Enriched | LR | TF-IDF + 37 ontológicas | ver artifacts | ver artifacts |
| **Mejora** | - | - | +37 features | consultar comparación | consultar |

### Deep Learning: Transformers vs Transformers + Ontología

| Notebook | Enfoque | Arquitectura | Parámetros | Features | F1-macro |
|----------|---------|--------------|------------|----------|----------|
| `BSL_DL_gld_xlmroberta_01.ipynb` | Baseline | XLM-RoBERTa | 270M | CLS token (768) | ver artifacts |
| `ENR_DL_gld_xlmroberta_ontology_01.ipynb` | Enriched | XLM-RoBERTa + Fusión | 270M + fusion layer | CLS (768) + Ontology (37) | ver artifacts |
| **Mejora** | - | +Fusion Layer | +512 fusion params | +37 semantic features | consultar |

**Notas:** 
- Todos los modelos usan el mismo split compartido (GEN_split_gld_reddit_indices_v01.joblib)
- Seed 42 fijo para reproducibilidad
- Consulte `artifacts/` para cifras actualizadas y comparaciones estadísticas

---

## Notebooks Futuros Planeados

### Baseline (BSL)
```
BSL_ML_gld_svm_01.ipynb              # SVM baseline
BSL_ML_gld_random_forest_01.ipynb    # Random Forest
BSL_DL_gld_bert_base_01.ipynb        # BERT base
BSL_EDA_gld_label_analysis_01.ipynb  # Análisis de distribución de labels
```

### Enriched (ENR)
```
ENR_ML_gld_svm_ontology_01.ipynb             # SVM + features ontológicas
ENR_DL_gld_bert_ontology_01.ipynb            # BERT + ontología fusionada
ENR_FE_gld_semantic_features_01.ipynb        # Feature engineering semántico avanzado
ENR_VIZ_gld_coverage_analysis_01.ipynb       # Análisis cobertura ontológica
ENR_CMP_gld_bsl_vs_enr_analysis_01.ipynb     # Comparación estadística BSL vs ENR
```

### General (GEN)
```
GEN_UTIL_gld_split_generator_02.ipynb        # Generador de splits v02 con validación
GEN_PREP_silver_to_gold_pipeline_01.ipynb    # Pipeline automatizado silver → gold
```

---

## 📁 Estructura de Directorios

```
notebooks/
├── INDEX.md                                      # Este archivo (índice completo)
├── EJECUCION_COMPLETADA.md                      # Log de ejecuciones
├── ONTOLOGY_VIZ_README.md                       # Guía de visualización ontológica
│
├── BSL_EDA_slv_temporal_01.ipynb                # ┐
├── BSL_ML_gld_tfidf_lr_01.ipynb                 # │ Baseline
├── BSL_DL_gld_xlmroberta_01.ipynb               # ┘ (sin ontología)
│
├── ENR_ML_gld_tfidf_lr_01.ipynb                 # ┐
├── ENR_DL_gld_xlmroberta_ontology_01.ipynb      # │ Enriched
└── ENR_VIZ_gld_ontology_01.ipynb                # ┘ (con ontología)
```

**Módulos de soporte (reutilizables):**
```
src/
├── ontology/
│   ├── __init__.py
│   └── enricher.py                              # OntologyEnricher (37 features)
├── models/
│   ├── __init__.py
│   ├── xlmroberta_base.py                       # XLMRobertaClassifier wrapper
│   └── xlmroberta_enriched.py                   # XLMRobertaEnrichedClassifier (fusion)
├── training/
│   ├── __init__.py
│   └── dl_trainer.py                            # DLTrainer con progress callbacks
└── evaluation/
    ├── __init__.py
    └── dl_metrics.py                            # Métricas comprehensivas + plots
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

**Última actualización:** 10 de Noviembre, 2025  
**Mantenido por:** Felipe Rosero - Tesis USFQ  
**Nomenclatura:** `{BSL|ENR|GEN}_{TIPO}_{LAYER}_{MODELO}_{SEQ}.ipynb`  
**Arquitectura modular:** Notebooks usan módulos reutilizables en `src/` (ontology, models, training, evaluation)

````
