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

#### **Modelos Tradicionales (FASE 1)**
- **Representación textual**: TF-IDF [5]
- **Clasificador base**: LogisticRegression de scikit-learn [4]
- **Features ontológicas (37)**:
  - 10 conceptos de dominio (IA, ML, Tecnología, Datos, Algoritmo, Robot, Automatización, Ética, Innovación, Futuro)
  - 4 emociones VAD (miedo, ira, alegría, tristeza)
  - 3 modificadores de polaridad (intensificador, negación, atenuador)
  - 20 métricas compuestas (densidades, ratios, diversidad, complejidad)
- **División de datos**: 60/20/20 (train/val/test) sin overlap
- **Evaluación**: F1-macro, precision, recall (macro y weighted)

#### **Modelos Deep Learning (FASE 2)** ⭐ **NUEVO**

##### **1. CNN 1D (Kim 2014)** ✅ COMPLETADO
- **Arquitectura**: Convolutional Neural Network con multi-kernel [3,4,5]
- **Notebooks**:
  - `BSL_DL_gld_cnn1d_02.ipynb` (Baseline): F1=0.5512, Acc=62.85%
  - `ENR_DL_gld_cnn1d_02.ipynb` (Enriched): F1=0.5527, Acc=60.06%
- **Ventaja**: 100x más rápido que BiLSTM (~7 seg vs ~15 min)
- **Limitación**: Mejora marginal con ontología (+0.27% F1)
- **Documentación**: [`Documents/Technical/RESUMEN_IMPLEMENTACION_CNN1D.md`](Documents/Technical/RESUMEN_IMPLEMENTACION_CNN1D.md)

##### **2. Mistral-7B (LoRA fine-tuning)** ✅ COMPLETADO
- **Arquitectura**: Large Language Model (7B parámetros) con LoRA adapters
- **Tecnología**: 
  - Quantization 4-bit NF4 (reduce VRAM 28GB → ~7GB)
  - LoRA rank=16, alpha=32 (~1% params entrenables)
  - Prompt engineering con/sin features ontológicas
- **Notebooks**:
  - `BSL_DL_gld_mistral_03.ipynb` (Baseline): F1=0.4740, Acc=58.20%
  - `ENR_DL_gld_mistral_03.ipynb` (Enriched): F1=0.4833, Acc=55.73%
- **Bug crítico resuelto**: Loss masking incorrecto (entrenaba en todo el prompt)
- **Documentación**: 
  - [`Documents/Technical/RESULTADOS_MISTRAL_BSL.md`](Documents/Technical/RESULTADOS_MISTRAL_BSL.md)
  - [`Documents/Technical/RESULTADOS_MISTRAL_ENR.md`](Documents/Technical/RESULTADOS_MISTRAL_ENR.md)

**📖 Documentación**:
- **Dataset**: [`Documents/Technical/GUIA_USO_DATASET_GOLD_v05.md`](Documents/Technical/GUIA_USO_DATASET_GOLD_v05.md)
- **Ontología**: [`Documents/Technical/DOCUMENTACION_ONTOLOGIA_v04.md`](Documents/Technical/DOCUMENTACION_ONTOLOGIA_v04.md)
- **Índice completo**: [`Documents/Technical/README.md`](Documents/Technical/README.md)

English notes: We use TF-IDF [5] and scikit-learn LogisticRegression [4]; ontology with OWL 2 and SHACL [8][9].

## Experimentos / Experiments

### **FASE 1: Modelos Tradicionales (Machine Learning)**
- Baseline: TF-IDF + LogisticRegression (scikit-learn) [4][5].
- Enriched: TF-IDF + rasgos ontológicos (RRO) [8][9].
- Los experimentos generan artifacts (modelos, métricas) en `artifacts/BSL/` y `artifacts/ENR/`.

### **FASE 2: Modelos Deep Learning** ⭐ **NUEVO**
- **CNN 1D** (Kim 2014) ✅ Completado:
  - BSL: Baseline sin ontología → `artifacts/BSL/models/BSL_model_gld_cnn1d_02.pt`
  - ENR: Enriched con 9 features ontológicas → `artifacts/ENR/models/ENR_model_gld_cnn1d_02.pt`
- **Mistral-7B** (LoRA fine-tuning) ✅ Completado:
  - BSL: Baseline con prompt simple → `artifacts/BSL/models/BSL_model_gld_mistral_03/`
  - ENR: Prompt con 6 features ontológicas → `artifacts/ENR/models/ENR_model_gld_mistral_03/`
  - Bug crítico resuelto: Loss masking para clasificación causal

## Resultados / Results

Los siguientes resultados se generan automáticamente desde los archivos JSON en `artifacts/`.

### **FASE 1: Modelos Tradicionales (Machine Learning)**

<!-- RESULTS_TABLE_START -->
| Modelo | Accuracy | F1 Macro | Precision Macro | F1 Weighted |
|--------|----------|----------|-----------------|-------------|
| Baseline (TF-IDF + LR) | 0.619 | 0.562 | 0.5814207650273224 | - |
| Enriched (TF-IDF + Ontology) | 0.576 | 0.554 | - | 0.5766457716087523 |
<!-- RESULTS_TABLE_END -->

Notas:
- Las cifras se actualizan leyendo `artifacts/BSL/metrics/BSL_metric_gld_performance_v01.json` y `artifacts/ENR/metrics/ENR_metric_gld_performance_v01.json`.

### **FASE 2: Modelos Deep Learning** ⭐ **NUEVO**

#### **CNN 1D (Convolutional Neural Networks)** ✅ COMPLETADO

| Modelo | F1-Macro | Accuracy | Params | Tiempo Train |
|--------|----------|----------|--------|--------------|
| **CNN 1D BSL** (solo texto) | **0.5512** | **62.85%** | 1.87M | ~7 seg |
| **CNN 1D ENR** (texto + 9 features ontológicas) | **0.5527** | **60.06%** | 1.87M | ~12 seg |

**Resultados por clase (CNN BSL)**:
- Negativo: F1=0.49, Precision=0.60, Recall=0.41
- Neutro: F1=0.51, Precision=0.43, Recall=0.63
- Positivo: F1=0.65, Precision=0.71, Recall=0.60

**Análisis**:
- Mejora con ontología: **+0.27% F1-Macro** (marginal)
- Clase Neutro: +13.2% F1 con ontología ✅
- Clase Positivo: -7.4% F1 con ontología ⚠️
- **Conclusión**: CNN 1D no aprovecha bien features globales. BiLSTM recomendado para fusión ontológica.

**Documentación**: [`Documents/Technical/RESUMEN_IMPLEMENTACION_CNN1D.md`](Documents/Technical/RESUMEN_IMPLEMENTACION_CNN1D.md)

#### **Mistral-7B (Large Language Model)** ✅ COMPLETADO

| Modelo | F1-Macro | Accuracy | Params Entrenables | VRAM | Tiempo Train |
|--------|----------|----------|-------------------|------|--------------|
| **Mistral-7B BSL** (prompt simple) | **0.4740** | **58.20%** | 67M (0.93%) | ~7 GB | ~6.2 min |
| **Mistral-7B ENR** (prompt + 6 features ontológicas) | **0.4833** | **55.73%** | 67M (0.93%) | ~7 GB | ~7.8 min |

**Resultados por clase (Mistral BSL)**:
- Negativo: F1=0.24, Precision=0.70, Recall=0.14
- Neutro: F1=0.48, Precision=0.48, Recall=0.49
- Positivo: F1=0.70, Precision=0.64, Recall=0.78 ✅

**Resultados por clase (Mistral ENR)**:
- Negativo: F1=0.28 (+18.5%), Precision=0.60, Recall=0.18 ✅
- Neutro: F1=0.52 (+8.0%), Precision=0.44, Recall=0.64 ✅
- Positivo: F1=0.65 (-7.9%), Precision=0.68, Recall=0.61

**Análisis**:
- Mejora con ontología: **+1.96% F1-Macro** (7x mayor impacto que en CNN) ✅
- Features ontológicas ayudan a clases minoritarias (Negativo +18.5%, Neutro +8.0%)
- Trade-off: Peor performance en clase mayoritaria (Positivo -7.9%)
- **Limitación crítica**: Dataset muy pequeño (968 train) para LLMs
- CNN 1D supera a Mistral: 0.5512 vs 0.4740 (-14%) ⚠️

**Bug crítico resuelto**:
- **Problema**: Dataset entrenaba en TODO el prompt (instruction + response)
- **Solución**: Loss masking correcto (solo entrenar en tokens del label)
- **Impacto**: F1 mejoró de 0.2683 → 0.4740 (+77%) después de corrección

**Tecnología**:
- LoRA adapters (rank=16, alpha=32, dropout=0.1)
- Quantization 4-bit NF4 (reduce 28GB → 7GB VRAM)
- Prompt engineering: Features ontológicas como "contexto semántico"
- Training: 3 epochs, AdamW 8-bit, cosine LR schedule

**Conclusión**: 
- ❌ **NO recomendado para producción** (peor que CNN, 37x más lento)
- ✅ **Interesante para investigación** (mayor impacto de features ontológicas en LLMs)
- 📊 Dataset pequeño es limitación fundamental para fine-tuning de LLMs

**Documentación completa**:
- BSL: [`Documents/Technical/RESULTADOS_MISTRAL_BSL.md`](Documents/Technical/RESULTADOS_MISTRAL_BSL.md)
- ENR: [`Documents/Technical/RESULTADOS_MISTRAL_ENR.md`](Documents/Technical/RESULTADOS_MISTRAL_ENR.md)
- Notebooks: `BSL_DL_gld_mistral_03.ipynb`, `ENR_DL_gld_mistral_03.ipynb`

#### **XLM-RoBERTa (Multilingual Transformer)** ✅ COMPLETADO

| Modelo | F1-Macro | Accuracy | Params Entrenables | Estrategia | Tiempo Train |
|--------|----------|----------|-------------------|------------|--------------|
| **XLM-RoBERTa BSL** (solo texto) | **0.4350** | **47.99%** | 590K (0.21%) | Feature Extraction ✅ | ~12 seg |
| **XLM-RoBERTa ENR** (texto + 9 features ontológicas) | **0.3055** | **46.13%** | 890K (0.32%) | Fusión Tardía | ~28 seg |

**Resultados por clase (XLM-RoBERTa BSL)**:
- Negativo: F1=0.28, Precision=0.32, Recall=0.22
- Neutro: F1=0.49, Precision=0.44, Recall=0.55 ✅
- Positivo: F1=0.54, Precision=0.58, Recall=0.49

**Resultados por clase (XLM-RoBERTa ENR)**:
- Negativo: F1=0.27 (-3.2%), Precision=0.22, Recall=0.35
- Neutro: F1=0.00 (**-100%** COLAPSO TOTAL) ❌❌❌
- Positivo: F1=0.65 (+21.1%), Precision=0.54, Recall=0.81 ✅

**Análisis**:
- Features ontológicas **EMPEORAN** rendimiento: **-29.78% F1-Macro** ❌
- Clase Neutro: Colapso total (F1=0.49 → 0.00, modelo NUNCA predice Neutro)
- Contraste con Mistral: Prompt engineering (+1.96%) > Fusión tardía (-29.78%)
- BSL requiere Feature Extraction (frozen encoder) para evitar overfitting

**Problema de Full Fine-Tuning:**
- Primer intento: Fine-tuning completo → F1=0.19 (COLAPSO)
- Solución: Congelar encoder → F1=0.43 (+120% mejora)
- Ratio crítico: 278M params / 968 train = 287,190:1 (overfitting severo)

**Por qué fallan las features en XLM-RoBERTa (vs Mistral):**

| Aspecto | Mistral ENR ✅ | XLM-RoBERTa ENR ❌ |
|---------|---------------|-------------------|
| **Integración** | Prompt engineering | Fusión tardía (concat) |
| **Contexto** | Features en texto | Features como vectores numéricos |
| **Aprendizaje** | Modelo "entiende" semántica | Sin contexto semántico |
| **Resultado** | +1.96% mejora | -29.78% degradación |

**Lecciones aprendidas:**
1. **Dataset pequeño** (968 train) requiere Feature Extraction obligatorio
2. **Fusión tardía NO funciona** con features semánticas en XLM-RoBERTa
3. **Prompt engineering > Fusión vectorial** para integrar features ontológicas
4. Features sesgadas (6/9 son `*_Neutro`) confunden modelo híbrido simple
5. **CNN 1D sigue siendo el mejor** (F1=0.55) para este dataset

**Conclusión**:
- ✅ **Usar XLM-RoBERTa BSL** (frozen) si se necesita transformer (F1=0.43)
- ❌ **NO usar XLM-RoBERTa ENR** (features empeoran todo)
- 🏆 **CNN 1D sigue siendo mejor opción** (F1=0.55, +26% sobre XLM-R BSL)
- 💡 Para features ontológicas: usar prompt engineering (Mistral) o CNN con fusión mejorada

**Documentación completa**:
- BSL: [`Documents/Technical/RESULTADOS_XLMR_BSL.md`](Documents/Technical/RESULTADOS_XLMR_BSL.md)
- ENR: [`Documents/Technical/RESULTADOS_XLMR_ENR.md`](Documents/Technical/RESULTADOS_XLMR_ENR.md)
- Notebooks: `BSL_DL_gld_xlmr_05.ipynb`, `ENR_DL_gld_xlmr_05.ipynb`

#### **Tabla Comparativa Final: Todos los Modelos Deep Learning**

| Modelo | Tipo | F1-Macro | Accuracy | Features Ontológicas | Cambio vs BSL | Ranking |
|--------|------|----------|----------|---------------------|---------------|---------|
| **CNN 1D** | BSL | **0.5512** | 62.85% | - | - | 🥇 **MEJOR** |
| CNN 1D | ENR | 0.5527 | 60.06% | ✅ 9 features (fusión) | +0.27% | 🥈 |
| **Mistral-7B** | ENR | 0.4833 | 55.73% | ✅ 6 features (prompt) | **+1.96%** ✅ | 🥉 |
| Mistral-7B | BSL | 0.4740 | 58.20% | - | - | 4º |
| **XLM-RoBERTa** | BSL | 0.4350 | 47.99% | - | - | 5º |
| BiLSTM | BSL | 0.3740 | 52.63% | - | - | 6º |
| **XLM-RoBERTa** | ENR | 0.3055 | 46.13% | ❌ 9 features (fusión) | **-29.78%** ❌ | 7º **PEOR** |

**Conclusiones generales:**
1. **CNN 1D domina** en todos los escenarios (F1=0.55, 62% accuracy)
2. **Features ontológicas:**
   - ✅ Funcionan en Mistral (+1.96% con prompt engineering)
   - ⚠️ Impacto marginal en CNN (+0.27% con fusión)
   - ❌ Fallan en XLM-RoBERTa (-29.78% con fusión tardía)
3. **Estrategia de integración es crítica:**
   - Prompt engineering > Fusión tardía para LLMs
   - Dataset pequeño (968 train) limita modelos grandes
4. **Ranking final por F1-Macro:**
   - 🥇 CNN 1D BSL: 0.5512
   - 🥈 CNN 1D ENR: 0.5527
   - 🥉 Mistral ENR: 0.4833
   - 4º Mistral BSL: 0.4740
   - 5º XLM-R BSL: 0.4350
   - 6º BiLSTM: 0.3740
   - 7º XLM-R ENR: 0.3055 (peor que baseline)

**Recomendación final:**
- **Producción:** CNN 1D BSL (mejor rendimiento, 100x más rápido que LLMs)
- **Investigación:** Mistral ENR (mejor aprovechamiento de features ontológicas)
- **Evitar:** XLM-RoBERTa ENR (features empeoran severamente el modelo)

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

## 🚀 Ejecución del Proyecto con Make

### Instalación Rápida

```bash
# 1. Clonar repositorio
git clone https://github.com/feliperosero/analisis_sentimental_reddit.git
cd analisis_sentimental_reddit

# 2. Instalar dependencias
make install-dependences

# 3. Activar entorno
source .venv/bin/activate  # o usar: source activate_env.sh
```

### Pipeline de Datos

```bash
# Pipeline completo (Bronze → Silver → Gold)
make bronze              # Ingesta de Reddit (proceso continuo, Ctrl+C para parar)
make silver              # Limpieza y procesamiento
make gold                # Enriquecimiento ontológico (37 features)
```

### Ejecución de Modelos

**Modelos individuales (ML - rápidos, <1 minuto)**:
```bash
make bsl-ml-lr           # Logistic Regression baseline
make enr-ml-lr           # Logistic Regression con ontología (MEJOR ML, F1=0.5857)
make bsl-ml-rf           # Random Forest baseline
make enr-ml-rf           # Random Forest con ontología
make bsl-ml-xgb          # XGBoost baseline
make bsl-ml-svm          # SVM baseline
```

**Modelos Deep Learning (7 seg - 15 min)**:
```bash
make bsl-dl-cnn          # CNN 1D baseline (MEJOR MODELO, F1=0.5512, ~7 seg)
make enr-dl-cnn          # CNN 1D con ontología (~12 seg)
make bsl-dl-bilstm       # BiLSTM baseline (~15 min)
make bsl-dl-mistral      # Mistral-7B LoRA baseline (~6 min, requiere GPU)
make enr-dl-mistral      # Mistral-7B con ontología (~8 min)
make bsl-dl-xlmr         # XLM-RoBERTa baseline (~12 seg)
make enr-dl-xlmr         # XLM-RoBERTa con ontología (⚠️ NO usar, F1 colapsa -29%)
```

**Modelos RAG (13 min)**:
```bash
make bsl-rag-llama       # LLaMA 3 baseline (~13 min)
make enr-rag-llama       # LLaMA 3 + ontología FAISS (~13 min, +6.62% mejora)
```

### Ejecución Agrupada

```bash
# Ejecutar todos los modelos ML (baseline)
make bsl-ml              # LR + RF + XGB + SVM (~1 min)

# Ejecutar todos los modelos ML (enriquecidos)
make enr-ml              # LR + RF + XGB + SVM con ontología (~1 min)

# Ejecutar todos los modelos DL (baseline)
make bsl-dl              # BiLSTM + CNN + Mistral + XLM-R (~25 min)

# Ejecutar todos los modelos DL (enriquecidos)
make enr-dl              # BiLSTM + CNN + Mistral + XLM-R con ontología (~30 min)

# Ejecutar TODOS los modelos baseline
make run-bsl             # Todos los ML + DL + RAG baseline (~40 min)

# Ejecutar TODOS los modelos enriquecidos
make run-enr             # Todos los ML + DL + RAG con ontología (~45 min)

# Ejecutar TODOS los modelos (baseline + enriquecidos)
make run-all-models      # Pipeline completo de modelos (~1.5 horas)
```

### Validación

```bash
make validate-nomenclature  # Validar nomenclatura de notebooks y artifacts
make help                    # Ver todos los comandos disponibles
```

### Ejemplos de Uso Común

```bash
# Caso 1: Solo quiero el mejor modelo ML
make gold                # Generar features ontológicas
make enr-ml-lr          # Entrenar LR con ontología (F1=0.5857, <1 seg)

# Caso 2: Comparar baseline vs enriquecido para CNN
make bsl-dl-cnn         # CNN sin ontología (F1=0.5512, ~7 seg)
make enr-dl-cnn         # CNN con ontología (F1=0.5527, ~12 seg)

# Caso 3: Reproducir todos los experimentos de la tesis
make run-all-models     # Ejecuta 20 modelos completos (~1.5 horas)

# Caso 4: Pipeline completo desde cero
make bronze             # Ingesta (30 min, requiere credenciales Reddit)
make silver             # Limpieza (5 min)
make gold               # Enriquecimiento (10 min)
make run-all-models     # Todos los modelos (1.5 horas)
```

**Tiempos de ejecución** (GPU RTX 3090):
- ML (LR, SVM, RF, XGB): <1 seg - 45 seg
- CNN 1D: ~7-12 seg
- BiLSTM: ~15 min
- Mistral-7B LoRA: ~6-8 min
- XLM-RoBERTa: ~12-28 seg
- LLaMA 3 RAG: ~13 min

**Requisitos**:
- Python 3.12
- 16GB RAM (32GB recomendado para LLMs)
- GPU con 8GB VRAM (opcional, acelera DL 10-100x)
- Espacio: 20GB libres

**Ver documentación completa**: `Documents/Operations/deployment.md`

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
