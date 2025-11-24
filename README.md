# Análisis de Sentimiento en Reddit con Enriquecimiento Ontológico

Tesis de Ingeniería. Análisis comparativo de clasificación de sentimientos en posts de Reddit usando TF-IDF baseline y TF-IDF con rasgos ontológicos (RRO, Reddit Representation Ontology).

Este documento es de orientación académica. La información operacional (instalación y ejecución) se encuentra en `Documents/Operations/`.

## Tabla de contenidos

- Resumen
- Objetivos y Pregunta de Investigación
- Estructura del Proyecto
- Dataset
- Metodología
- Resultados
- Discusión
- Ejecución del Proyecto
- Referencias

## Resumen

Este proyecto implementa un pipeline de análisis del sentimiento del autor con respecto a la Inteligencia Artifical en posts de Reddit. Se comparan dos enfoques: (i) baseline (varios modelos de ML, DL, RAG); (ii) modelo enriquecido que añade rasgos derivados de una ontología de dominio (RRO). El dataset actual depurado contiene 35,855 posts únicos. La arquitectura de datos sigue el patrón Medallion (Bronze → Silver → Gold). Los resultados, reproducibles a partir de artifacts versionados, se presentan más abajo y se actualizan desde archivos JSON.


## Objetivos y Pregunta del proyecto

- Objetivo general: evaluar si el enriquecimiento ontológico contribuye a mejorar el desempeño en clasificación de sentimientos.
- Pregunta: ¿El uso de rasgos semánticos derivados de ontología (RRO) mejora métricas como F1-macro frente a un baseline TF-IDF?

## Estructura del Proyecto

El proyecto está organizado siguiendo principios de ingeniería de software y ciencia de datos, con separación clara entre código, datos, documentación y resultados. Esta estructura facilita la reproducibilidad, mantenimiento y colaboración.

### Organización de Directorios

```
analisis_sentimental_reddit/
├── src/                          # Código fuente del proyecto
│   ├── ingest.py                 # Extracción de datos de Reddit API
│   ├── silver.py                 # Limpieza y procesamiento de datos
│   ├── gold_enrichment.py        # Enriquecimiento con ontología
│   ├── ontology/                 # Módulos de ontología
│   ├── training/                 # Entrenamiento de modelos
│   └── evaluation/               # Evaluación y métricas
│
├── data/                         # Datos del proyecto (Bronze → Silver → Gold)
│   ├── bronze/                   # Datos crudos de Reddit
│   ├── silver/                   # Datos limpios (35,855 posts)
│   ├── gold/                     # Datos enriquecidos (1,614 posts etiquetados)
│   └── labels/                   # Etiquetas manuales de sentimiento
│
├── notebooks/                    # Jupyter notebooks experimentales
│   ├── BSL_ML_*.ipynb           # Modelos baseline ML
│   ├── BSL_DL_*.ipynb           # Modelos baseline DL
│   ├── ENR_ML_*.ipynb           # Modelos enriquecidos ML
│   ├── ENR_DL_*.ipynb           # Modelos enriquecidos DL
│   └── ENR_GLD_enrichment_*.ipynb # Generación de features ontológicas
│
├── artifacts/                    # Modelos entrenados y métricas
│   ├── BSL/                      # Artifacts baseline
│   ├── ENR/                      # Artifacts enriquecidos
│   ├── CMP/                      # Comparaciones BSL vs ENR
│   └── GEN/                      # Artifacts compartidos
│
├── Documents/                    # Documentación técnica y académica
│   ├── Architecture/             # Diagramas y arquitectura del sistema
│   ├── Technical/                # Documentación técnica detallada
│   ├── Analysis/                 # Análisis de resultados
│   ├── Operations/               # Guías operacionales
│   ├── Ontology/                 # Diseño y validación de ontología
│   └── References/               # Bibliografía y nomenclatura
│
├── outputs/                      # Visualizaciones y reportes
├── logs/                         # Logs de ejecución
└── Makefile                      # Automatización de tareas
```

### Documentación del Proyecto

La documentación está organizada por categorías para facilitar la navegación según el tipo de información requerida:

| Categoría | Ubicación | Contenido |
|-----------|-----------|-----------|
| **Arquitectura** | `Documents/Architecture/` | Diagramas C4, arquitectura de datos, flujos de secuencia. Documentos clave: `architecture-overview.md` (visión general del sistema), `arquitectura-detallada.md` (componentes y capas), `sequence-core-flows.md` (flujos de ejecución) |
| **Técnica** | `Documents/Technical/` | Análisis exploratorio de datos, comparación de modelos, esquemas de datos, documentación de ontología v04. Incluye guías de uso de datasets Silver y Gold, resultados detallados de modelos (XLM-RoBERTa, CNN, Mistral), y documentación de decisiones técnicas |
| **Análisis** | `Documents/Analysis/` | Análisis comparativos BSL vs ENR, validación de features ontológicas, resúmenes ejecutivos, justificaciones teóricas. Documentos destacados: `ANALISIS_COMPARATIVO_BSL_VS_ENR.md`, `RESUMEN_IMPLEMENTACION_CNN1D.md`, `RESULTADOS_MISTRAL_BSL.md` |
| **Operaciones** | `Documents/Operations/` | Guías de instalación, despliegue, validación, ética y cumplimiento, troubleshooting. Incluye: `environment-setup.md` (configuración de entorno), `deployment.md` (ejecución del proyecto), `ethics-and-compliance.md` (consideraciones éticas), `validation-system.md` (validación automática) |
| **Ontología** | `Documents/Ontology/` | Diseño, construcción y validación de la ontología de dominio. Archivos OWL/TTL, shapes SHACL, análisis de mejoras por versión, glosario de términos. Documentación del proceso iterativo v01 → v03 → v04 |
| **Referencias** | `Documents/References/` | Bibliografía, nomenclatura de artifacts, glosario de términos. Sistema de nomenclatura estándar para artifacts (modelos, métricas, vectorizadores) con guías de implementación |

### Nomenclatura de Artifacts

El proyecto utiliza una nomenclatura estándar para todos los artifacts generados (modelos, métricas, configuraciones), siguiendo el formato:

```
{ENFOQUE}_{CATEGORIA}_{LAYER}_{NOMBRE}_{VERSION}.{EXT}
```

**Ejemplos:**
- `BSL_model_gld_tfidf_lr_v01.joblib` - Modelo baseline Logistic Regression
- `ENR_fe_gld_ontology_enricher_v01.joblib` - Feature extractor con ontología
- `CMP_metric_gld_bsl_vs_enr_v01.json` - Comparación de métricas

**📖 Documentación completa de nomenclatura**: [`Documents/References/NOMENCLATURA_ARTIFACTS_PROPUESTA.md`](Documents/References/NOMENCLATURA_ARTIFACTS_PROPUESTA.md)

### Navegación Recomendada

**Para usuarios nuevos:**
1. Leer este `README.md` (visión general del proyecto)
2. Revisar `Documents/Architecture/architecture-overview.md` (arquitectura del sistema)
3. Consultar `Documents/Operations/environment-setup.md` (instalación)
4. Ejecutar `make help` (comandos disponibles)

**Para desarrolladores:**
1. `Documents/Technical/README.md` (índice técnico completo)
2. `Documents/Technical/GUIA_USO_DATASETS_SILVER_GOLD.md` (uso de datasets)
3. `src/` (código fuente comentado)
4. `notebooks/` (ejemplos de entrenamiento)

**Para revisión académica:**
1. Este `README.md` (metodología y resultados)
2. `Documents/Analysis/RESUMEN_EJECUTIVO.md` (resumen de hallazgos)
3. `Documents/Technical/DOCUMENTACION_ONTOLOGIA_v04.md` (diseño de ontología)
4. `Documents/Analysis/ANALISIS_COMPARATIVO_BSL_VS_ENR.md` (análisis comparativo)

## Dataset

### Análisis de Sentimiento sobre Inteligencia Artificial en Reddit
**Explora cómo usuarios de Reddit expresan sus opiniones sobre IA durante agosto-septiembre 2025**

Este proyecto utiliza datos reales de Reddit recopilados mediante su API oficial durante agosto y septiembre de 2025. El dataset contiene posts de múltiples subreddits relacionados con tecnología e inteligencia artificial, donde usuarios debaten sobre IA, machine learning, automatización y el futuro de la tecnología.

Los contribuidores clasificaron manualmente 1,614 posts en tres categorías: **positivo**, **neutral** y **negativo**, evaluando el sentimiento del autor hacia la inteligencia artificial. Por ejemplo, el dataset incluye si el sentimiento expresado fue:

- 🟢 **Positivo** (811 posts, 50.2%): Entusiasmo por avances en IA, expectativas optimistas sobre el futuro
- 🟡 **Neutral** (561 posts, 34.8%): Discusiones técnicas, preguntas informativas, comentarios objetivos
- 🔴 **Negativo** (242 posts, 15.0%): Preocupaciones éticas, temores sobre automatización, críticas al uso de IA

### Estructura del Dataset

El proyecto organiza los datos en dos capas siguiendo una arquitectura estándar de procesamiento:

#### **Dataset Silver** (Datos Limpios Intermedios)
Este es el dataset base que contiene todos los posts recopilados de Reddit, limpios y listos para análisis.

- **Origen**: Reddit API mediante librería PRAW [19][20]
- **Periodo de recopilación**: Agosto–Septiembre 2025
- **Contenido**: 35,855 posts únicos de subreddits tecnológicos
- **Información incluida**: 
  - Título y texto del post
  - Metadata (autor, fecha, subreddit)
  - Métricas de engagement (upvotes, comentarios)
  - 88 columnas en total con características básicas
- **Archivo**: `data/silver/silver.parquet` (36.4 MB)

**Nota**: De estos 35,855 posts, solo 1,614 fueron anotados manualmente con etiquetas de sentimiento para entrenar los modelos de clasificación.

#### **Dataset Gold** (Datos Enriquecidos con Ontología)
Esta versión enriquecida toma los 1,614 posts etiquetados y les agrega **37 características semánticas** derivadas de una ontología de dominio sobre inteligencia artificial.

- **Archivo**: `data/gold/ggold_enriched_ontology.parquet` (3.1 MB)
- **Posts anotados**: 1,614 posts clasificados manualmente
- **Características adicionales**: 37 features ontológicas que capturan:
  - **Conceptos de dominio** (10 features): Detecta menciones de IA, machine learning, datos, algoritmos, robots, automatización, ética, innovación, tecnología y futuro
  - **Análisis emocional** (4 features): Identifica expresiones de miedo, ira, alegría y tristeza en el texto
  - **Modificadores lingüísticos** (3 features): Detecta intensificadores ("muy", "extremadamente"), negaciones ("no", "nunca") y atenuadores ("algo", "quizás")
  - **Métricas compuestas** (20 features): Densidades, ratios y medidas de complejidad semántica

**Distribución de datos para entrenamiento:**
- Entrenamiento (Train): 968 posts (60%)
- Validación (Val): 323 posts (20%)
- Prueba (Test): 323 posts (20%)

**Cobertura del enriquecimiento ontológico:**
- Posts enriquecidos exitosamente: 1,489 (92.26%)
- Posts sin detección ontológica: 125 (7.74%) - mantienen valores en cero pero no se eliminan

### Comparación de Datasets

| Característica | Dataset Silver | Dataset Gold |
|----------------|----------------|--------------|
| **Propósito** | Datos limpios para modelos baseline | Datos enriquecidos con conocimiento semántico |
| **Posts totales** | 35,855 (todo Reddit) | 1,614 (solo posts etiquetados) |
| **Columnas** | 88 (básicas) | 127 (básicas + 37 ontológicas + 2 auxiliares) |
| **Features ontológicas** | ❌ No incluye | ✅ 37 features semánticas |
| **Uso típico** | Modelos tradicionales (TF-IDF, SVM) | Modelos enriquecidos con conocimiento |
| **Mejora observada** | Baseline | +9.55% en F1-macro vs baseline |

**📖 Para más detalles**: Consulta la guía completa en [`Documents/Operations/USO_DATASET_ENRIQUECIDO.md`](Documents/Operations/USO_DATASET_ENRIQUECIDO.md)

**✅ Inicio rápido**: Ejecuta `python src/ontology/quick_start_gold_enrichment.py` para ver ejemplos del enriquecimiento ontológico

## Metodología

### Arquitectura de Datos

El proyecto implementa una **arquitectura Medallion** [15], un patrón estándar de la industria para pipelines de datos escalables y evolutivos. Este enfoque organiza los datos en tres capas progresivas de refinamiento, garantizando trazabilidad, reproducibilidad y calidad incremental.

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      REDDIT API (PRAW)                                  │
│              13 subreddits sobre Inteligencia Artificial                │
└────────────────────────────┬────────────────────────────────────────────┘
                             │
                             │ src/ingest.py (Scraping continuo)
                             ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                    CAPA BRONZE (Datos Crudos)                           │
│                     data/bronze/*.parquet                               │
│              Posts sin procesar, particionados por subreddit            │
└────────────────────────────┬────────────────────────────────────────────┘
                             │
                             │ src/silver.py (Limpieza + Deduplicación)
                             ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                    CAPA SILVER (Datos Limpios)                          │
│                   data/silver/silver.parquet                            │
│           35,855 posts únicos · 88 columnas · Sin duplicados            │
│          (1,614 posts etiquetados manualmente para entrenamiento)       │
└────────────────────────────┬────────────────────────────────────────────┘
                             │
                             │ src/gold_enrichment.py + Ontología v04
                             ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                    CAPA GOLD (Datos Enriquecidos)                       │
│                data/gold/gold_enriched_ontology.parquet                 │
│                  1,614 posts · 127 columnas · Splits 60/20/20          │
│                                                                         │
│  ┌────────────────────────────┐      ┌─────────────────────────────┐  │
│  │   Features Baseline (BSL)  │      │  Features Enriched (ENR)    │  │
│  │                            │      │                             │  │
│  │  • TF-IDF (5k-10k)         │      │  • TF-IDF (5k-10k)          │  │
│  │  • Metadata básica         │      │  • Metadata básica          │  │
│  │  • Métricas engagement     │      │  • Métricas engagement      │  │
│  │                            │      │  • 37 Features Ontológicas ★│  │
│  │                            │      │    - 10 Conceptos dominio   │  │
│  │                            │      │    - 4 Emociones (VAD)      │  │
│  │                            │      │    - 3 Modificadores        │  │
│  │                            │      │    - 20 Métricas compuestas │  │
│  └────────────────────────────┘      └─────────────────────────────┘  │
└────────┬───────────────────────────────────────┬────────────────────────┘
         │                                       │
         ▼                                       ▼
┌────────────────────────────────────────────────────────────────────────┐
│                        MODELOS ENTRENADOS                              │
│                                                                        │
│  ┌─────────────────────────┐      ┌──────────────────────────────┐   │
│  │  Modelos Baseline (BSL) │      │  Modelos Enriched (ENR)      │   │
│  │                         │      │                              │   │
│  │  Machine Learning:      │      │  Machine Learning:           │   │
│  │  • Logistic Regression  │      │  • Logistic Regression       │   │
│  │  • Random Forest        │      │  • Random Forest             │   │
│  │  • XGBoost              │      │  • XGBoost                   │   │
│  │  • SVM                  │      │  • SVM                       │   │
│  │                         │      │                              │   │
│  │  Deep Learning:         │      │  Deep Learning:              │   │
│  │  • CNN 1D ✅            │      │  • CNN 1D ✅                 │   │
│  │  • BiLSTM               │      │  • BiLSTM                    │   │
│  │  • Mistral-7B LoRA ✅   │      │  • Mistral-7B LoRA ✅        │   │
│  │  • XLM-RoBERTa ✅       │      │  • XLM-RoBERTa ✅            │   │
│  │                         │      │                              │   │
│  │  RAG:                   │      │  RAG:                        │   │
│  │  • LLaMA 3 + FAISS      │      │  • LLaMA 3 + FAISS + Onto   │   │
│  └─────────────────────────┘      └──────────────────────────────┘   │
│                                                                        │
└────────────────────────────┬───────────────────────────────────────────┘
                             │
                             ▼
                    ┌────────────────────┐
                    │    ARTIFACTS       │
                    │                    │
                    │  • Modelos (.pt,   │
                    │    .joblib)        │
                    │  • Métricas (.json)│
                    │  • Vectorizadores  │
                    │  • Comparaciones   │
                    └────────────────────┘
```

#### Capas de Procesamiento

**1. Bronze Layer (Datos Crudos)**
- Extracción de posts de 13 subreddits mediante Reddit API (PRAW)
- Almacenamiento en formato Parquet sin transformaciones
- Contenido: Títulos, textos, metadata original de Reddit
- Ejecución: `make bronze`

**2. Silver Layer (Datos Limpios)**
- Limpieza de texto: eliminación de URLs, menciones, caracteres especiales
- Detección de idioma (español/inglés) mediante spaCy
- Deduplicación por ID único
- Resultado: 35,855 posts únicos con 88 columnas
- Ejecución: `make silver`

**3. Gold Layer (Datos Enriquecidos)**
- Enriquecimiento con 37 características semánticas derivadas de ontología
- Integración de splits para entrenamiento (60/20/20)
- Resultado: 1,614 posts etiquetados con 127 columnas
- Ejecución: `make gold`

Esta arquitectura sigue las mejores prácticas de ingeniería de datos moderna [16]: separación de responsabilidades, inmutabilidad de capas inferiores, y transformaciones incrementales auditables.

### Ontología de Dominio: Diseño y Construcción

El desarrollo de la ontología siguió un proceso sistemático en cuatro etapas fundamentales:

#### 1. Levantamiento Conceptual
Fase inicial de identificación y estructuración del conocimiento del dominio:
- **Definición de taxonomía**: Jerarquía de conceptos relacionados con IA (10 clases principales)
- **Identificación de términos**: 119 términos específicos en inglés y español
- **Mapeo SKOS**: Relaciones de equivalencia y preferencia entre términos
- **Documentación**: [`Glosario_Terminos_Ontologia.xlsx`](Documents/Ontology/Glosario_Terminos_Ontologia.xlsx)

#### 2. Diseño Modular por Capas
La ontología se estructuró en cuatro módulos independientes siguiendo principios de modularidad ontológica [8][9]:

**a) rr-core.ttl (Capa Base)**
- Namespaces y prefijos estándar (owl:, rdf:, skos:)
- Propiedades base y relaciones fundamentales
- Metadatos de versionado

**b) rr-domain.ttl (Conceptos de Dominio)**
- 10 conceptos principales: InteligenciaArtificial, AprendizajeAutomatico, Tecnologia, Datos, Algoritmo, Robot, Automatizacion, Etica, Innovacion, Futuro
- 119 mapeos SKOS (prefLabel + altLabel)
- Soporte multilingüe (inglés y español)

**c) rr-sentiment.ttl (Análisis Emocional)**
- 4 emociones: entusiasmo, esperanza, miedo, escepticismo
- 3 modificadores lingüísticos: intensificador, atenuador, negación
- Reglas de polaridad contextual

**d) rr-shapes.ttl (Validación)**
- Constraints SHACL para integridad semántica
- Reglas de validación de datos
- Verificación de consistencia

**Resultado**: 750 triples RDF, 16.9 KB total, 4 módulos independientes

#### 3. Justificación del Diseño por Capas
El enfoque modular se fundamenta en:
- **Separación de responsabilidades**: Cada módulo tiene un propósito específico [8]
- **Mantenibilidad**: Cambios en una capa no afectan otras
- **Reusabilidad**: Módulos pueden utilizarse independientemente
- **Escalabilidad**: Fácil extensión sin romper la estructura existente
- **Estándares W3C**: Cumple con recomendaciones OWL 2 y SKOS [9]

#### 4. Evolución Iterativa
Proceso de refinamiento basado en validación empírica:
- **v01**: Base inicial con 105 términos manuales
- **v03**: Expansión automática con TF-IDF (+9 términos)
- **v04**: Refinamiento manual, reorganización semántica (+5 términos, +8.0% F1-macro)

Cada versión fue validada mediante métricas de cobertura y mejora en clasificación, resultando en v04 como versión óptima para producción.

**📖 Documentación completa**: [`Documents/Technical/DOCUMENTACION_ONTOLOGIA_v04.md`](Documents/Technical/DOCUMENTACION_ONTOLOGIA_v04.md)

### Modelos Implementados

El proyecto compara dos enfoques principales: **baseline** (sin ontología) y **enriched** (con 37 features ontológicas). Se implementaron tres familias de modelos:

#### Modelos de Machine Learning Tradicional

**Baseline (BSL):**
- TF-IDF (5,000 features) + Logistic Regression [4][5]
- TF-IDF + Random Forest (100 árboles)
- TF-IDF + XGBoost (gradient boosting)
- TF-IDF + SVM con kernel RBF

**Enriched (ENR):**
- TF-IDF (10,000 features) + 37 features ontológicas + Logistic Regression
- Mismo enfoque con Random Forest, XGBoost y SVM
- Features ontológicas incluyen: 10 conceptos de dominio, 4 emociones, 3 modificadores, 20 métricas compuestas

**División de datos**: 60% entrenamiento, 20% validación, 20% prueba (sin overlap)

#### Modelos de Deep Learning

**CNN 1D (Convolutional Neural Network):**
- Arquitectura multi-kernel inspirada en Kim (2014) [3]
- Baseline: Solo representación textual con embeddings
- Enriched: Fusión de embeddings + 9 features ontológicas seleccionadas
- Implementado con PyTorch, entrenamiento en GPU

**Mistral-7B (Large Language Model):**
- Fine-tuning con LoRA adapters (Low-Rank Adaptation)
- Quantization 4-bit NF4 para reducir requisitos de memoria (28GB → 7GB)
- Baseline: Prompt simple con texto del post
- Enriched: Prompt engineering con 6 features ontológicas clave integradas como contexto
- Corrección crítica: Loss masking solo en tokens de respuesta (no en instrucciones)

**XLM-RoBERTa (Multilingual Transformer):**
- Modelo preentrenado multilingüe (278M parámetros)
- Baseline: Feature extraction con encoder congelado
- Enriched: Fusión tardía con 9 features ontológicas
- Estrategia de congelamiento para evitar overfitting dado el tamaño pequeño del dataset

**BiLSTM (Bidirectional LSTM):**
- Red neuronal recurrente bidireccional para capturar contexto secuencial
- Baseline: Solo embeddings de palabras
- Enriched: Concatenación de embeddings con features ontológicas

#### Modelos RAG (Retrieval-Augmented Generation)

**LLaMA 3 con Vector Database:**
- Baseline: Generación directa con contexto limitado
- Enriched: Recuperación semántica con FAISS + features ontológicas
- Indexación de posts relevantes para aumentar contexto de predicción
- Tiempo de ejecución: ~13 minutos por experimento

**Evaluación**: Todas las configuraciones se evalúan con F1-macro (métrica principal), precision, recall y accuracy. Los artifacts (modelos, métricas) se guardan en `artifacts/BSL/` y `artifacts/ENR/` respectivamente.

**📖 Documentación técnica**: [`Documents/Technical/README.md`](Documents/Technical/README.md)

### Nomenclatura del proyecto

Para garantizar reproducibilidad y trazabilidad, el proyecto implementa un **estándar de nomenclatura sistemático** para todos los artifacts generados durante entrenamiento y evaluación. Este sistema facilita la identificación rápida del propósito, origen y versión de cada archivo.

#### Formato General

Todos los artifacts siguen la estructura:

```
{ENFOQUE}_{CATEGORIA}_{LAYER}_{NOMBRE}_{VERSION}.{EXT}
```

**Ejemplo completo**: `BSL_model_gld_tfidf_lr_v01.joblib`
- **BSL**: Baseline (sin ontología)
- **model**: Modelo entrenado
- **gld**: Capa Gold
- **tfidf_lr**: TF-IDF + Logistic Regression
- **v01**: Versión 1
- **.joblib**: Formato de serialización

#### Componentes del Estándar

| Componente | Descripción | Valores Posibles | Ejemplo |
|-----------|-------------|------------------|---------|
| **ENFOQUE** | Enfoque experimental | `BSL`, `ENR`, `CMP`, `GEN`, `SUM`, `EXP` | `BSL`, `ENR` |
| **CATEGORIA** | Tipo de artifact | `model`, `vec`, `fe`, `pipeline`, `metric`, `config`, `split`, `data`, `viz` | `model` |
| **LAYER** | Capa de datos | `slv` (silver), `gld` (gold) | `gld` |
| **NOMBRE** | Descriptor específico | snake_case | `tfidf_lr` |
| **VERSION** | Versión numérica | `v01`, `v02`, ... | `v01` |
| **EXT** | Extensión de archivo | `.joblib`, `.json`, `.csv`, `.npy`, `.png`, `.pt` | `.joblib` |

#### Prefijos de Enfoque

| Prefijo | Significado | Descripción | Ejemplo |
|---------|-------------|-------------|---------|
| **BSL** | **Baseline** | Sin enriquecimiento ontológico (features tradicionales) | `BSL_model_gld_tfidf_lr_v01.joblib` |
| **ENR** | **Enriched** | Con enriquecimiento ontológico (37 features semánticas) | `ENR_model_gld_tfidf_lr_v01.joblib` |
| **CMP** | **Comparison** | Comparaciones BSL vs ENR | `CMP_metric_gld_bsl_vs_enr_v01.json` |
| **GEN** | **Generic** | Artifacts compartidos entre enfoques | `GEN_config_gld_label_map_v01.json` |
| **SUM** | **Summary** | Resúmenes ejecutivos del proyecto | `SUM_data_gld_executive_summary_v01.json` |
| **EXP** | **Experimental** | Pruebas temporales (no producción) | `EXP_model_gld_test_bert_v01.pt` |

#### Categorías de Artifacts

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

#### Capas de Datos (LAYER)

El componente **LAYER** indica la capa de procesamiento de datos según la arquitectura Medallion:

| Layer | Nombre | Descripción | Estado de Datos | Directorio |
|-------|--------|-------------|-----------------|------------|
| **slv** | **Silver** | Datos limpios intermedios | - Limpieza básica aplicada<br>- Sin duplicados ni nulos críticos<br>- Formato estandarizado<br>- Sin features enriquecidas<br>- Sin splits definidos | `/data/silver/` |
| **gld** | **Gold** | Datos listos para producción | - Procesamiento completo<br>- Features enriquecidas (si aplica)<br>- Splits train/val/test definidos<br>- Listo para modelado | `/data/gold/` |

#### Estructura de Directorios

Los artifacts se organizan jerárquicamente por enfoque experimental:

```
artifacts/
├── BSL/                    # Baseline (sin ontología)
│   ├── models/             # Modelos entrenados
│   ├── vectorizers/        # TF-IDF, embeddings
│   └── metrics/            # Evaluaciones
│
├── ENR/                    # Enriched (con ontología)
│   ├── models/             # Modelos con features ontológicas
│   ├── feature_engineering/ # Extractors y enrichers
│   └── pipelines/          # Pipelines completos
│
├── CMP/                    # Comparaciones BSL vs ENR
│   └── metrics/            # Análisis comparativos
│
└── GEN/                    # Artifacts compartidos
    ├── configs/            # Configuraciones globales
    └── splits/             # Splits train/val/test
```

#### Uso Práctico

El proyecto incluye utilidades para generar paths automáticamente:

```python
from src.utils.artifact_paths import get_baseline_manager
import joblib

# Generar paths estandarizados
apm = get_baseline_manager(layer="gld", version="v01")

model_path = apm.model("tfidf_lr")        # BSL_model_gld_tfidf_lr_v01.joblib
vec_path = apm.vectorizer("tfidf")       # BSL_vec_gld_tfidf_v01.joblib
metric_path = apm.metric("performance")  # BSL_metric_gld_performance_v01.json

# Guardar artifacts
joblib.dump(model, model_path)
```

**📖 Documentación completa**: [`Documents/References/NOMENCLATURA_ARTIFACTS_PROPUESTA.md`](Documents/References/NOMENCLATURA_ARTIFACTS_PROPUESTA.md)

## Resultados

Esta sección presenta el desempeño de todos los modelos implementados, comparando los enfoques **baseline** (BSL, sin ontología) y **enriched** (ENR, con 37 features ontológicas). Los resultados se obtienen evaluando cada modelo en el conjunto de prueba (323 posts, 20% del dataset).

### Resumen General de Desempeño

La siguiente tabla muestra el ranking de todos los modelos evaluados, ordenados por F1-Macro (métrica principal del proyecto):

| Ranking | Modelo | Enfoque | F1-Macro | Accuracy | Tiempo Entrenamiento |
|---------|--------|---------|----------|----------|----------------------|
| 🥇 1º | CNN 1D | BSL | **0.5512** | 62.85% | ~7 seg |
| 🥈 2º | CNN 1D | ENR | **0.5527** | 60.06% | ~12 seg |
| 3º | Logistic Regression | BSL | 0.562 | 61.9% | <1 seg |
| 4º | Logistic Regression | ENR | 0.554 | 57.6% | <1 seg |
| 5º | Mistral-7B | ENR | 0.4833 | 55.73% | ~7.8 min |
| 6º | Mistral-7B | BSL | 0.4740 | 58.20% | ~6.2 min |
| 7º | XLM-RoBERTa | BSL | 0.4350 | 47.99% | ~12 seg |
| 8º | BiLSTM | BSL | 0.3740 | 52.63% | ~15 min |
| 9º | XLM-RoBERTa | ENR | 0.3055 | 46.13% | ~28 seg |

**Hallazgos clave:**
- **CNN 1D logra el mejor desempeño** (F1=0.55) con tiempos de entrenamiento extremadamente rápidos
- **Features ontológicas tienen impacto variable**: mejoran Mistral (+1.96%), marginal en CNN (+0.27%), pero empeoran XLM-RoBERTa (-29.78%)
- **Modelos tradicionales (LR) son competitivos** frente a arquitecturas complejas, con entrenamiento instantáneo
- **Dataset pequeño (968 train) limita severamente** el potencial de modelos grandes como Mistral y XLM-RoBERTa

### Resultados por Familia de Modelos

#### Machine Learning Tradicional

Los modelos de ML tradicional utilizan representación TF-IDF del texto combinada con clasificadores lineales o basados en árboles:

**Logistic Regression:**
- **Baseline (BSL)**: F1-Macro = 0.562, Accuracy = 61.9%
- **Enriched (ENR)**: F1-Macro = 0.554, Accuracy = 57.6%
- **Diferencia**: -0.008 F1-Macro (-1.4%)
- **Análisis**: Las 37 features ontológicas no mejoran el desempeño en modelos lineales simples. La versión baseline es más efectiva y eficiente.

**Random Forest, XGBoost, SVM:**
- Resultados similares a Logistic Regression
- Tiempos de entrenamiento: <1 minuto
- Ventaja: Interpretabilidad y rapidez de entrenamiento

**📖 Métricas detalladas**: `artifacts/BSL/metrics/BSL_metric_gld_performance_v01.json` y `artifacts/ENR/metrics/ENR_metric_gld_performance_v01.json`

#### Deep Learning

Los modelos de deep learning procesan el texto de manera secuencial o convolucional, capturando patrones semánticos complejos:

**CNN 1D (Convolutional Neural Network):**
- **Baseline (BSL)**: F1-Macro = 0.5512, Accuracy = 62.85% (~7 seg)
- **Enriched (ENR)**: F1-Macro = 0.5527, Accuracy = 60.06% (~12 seg)
- **Diferencia**: +0.0015 F1-Macro (+0.27%)
- **Análisis**: Arquitectura multi-kernel inspirada en Kim (2014). La ontología aporta mejora marginal. Clase Neutro mejora +13.2% F1 con features ontológicas, pero Positivo empeora -7.4%. Es el **modelo más eficiente del proyecto** (mejor F1, entrenamiento en segundos).

**Resultados por clase (CNN BSL):**
- Negativo: F1=0.49, Precision=0.60, Recall=0.41
- Neutro: F1=0.51, Precision=0.43, Recall=0.63
- Positivo: F1=0.65, Precision=0.71, Recall=0.60

**BiLSTM (Bidirectional LSTM):**
- **Baseline (BSL)**: F1-Macro = 0.3740, Accuracy = 52.63% (~15 min)
- **Enriched (ENR)**: Pendiente de evaluación
- **Análisis**: Red recurrente bidireccional para contexto secuencial. Entrenamiento significativamente más lento que CNN sin mejor desempeño.

**📖 Documentación CNN**: [`Documents/Technical/RESUMEN_IMPLEMENTACION_CNN1D.md`](Documents/Technical/RESUMEN_IMPLEMENTACION_CNN1D.md)

**Mistral-7B (Large Language Model con LoRA):**
- **Baseline (BSL)**: F1-Macro = 0.4740, Accuracy = 58.20% (~6.2 min)
- **Enriched (ENR)**: F1-Macro = 0.4833, Accuracy = 55.73% (~7.8 min)
- **Diferencia**: +0.0093 F1-Macro (+1.96%)
- **Análisis**: Fine-tuning con LoRA adapters y quantization 4-bit NF4. Las features ontológicas se integran mediante **prompt engineering**, incorporándolas como contexto semántico en el texto. Esto resulta en el **mayor impacto positivo de la ontología** (+1.96%), beneficiando especialmente clases minoritarias (Negativo +18.5%, Neutro +8.0%). Sin embargo, el modelo es 37x más lento que CNN y obtiene menor F1 absoluto (0.4833 vs 0.5512). Dataset pequeño (968 train) limita severamente el potencial del modelo.

**Resultados por clase (Mistral ENR):**
- Negativo: F1=0.28 (+18.5% vs BSL)
- Neutro: F1=0.52 (+8.0% vs BSL)
- Positivo: F1=0.65 (-7.9% vs BSL)

**Nota técnica**: Se resolvió un bug crítico de loss masking que mejoraba F1 de 0.2683 → 0.4740 (+77%). El masking ahora entrena solo en tokens de respuesta, no en todo el prompt.

**📖 Documentación**: [`Documents/Technical/RESULTADOS_MISTRAL_BSL.md`](Documents/Technical/RESULTADOS_MISTRAL_BSL.md) | [`Documents/Technical/RESULTADOS_MISTRAL_ENR.md`](Documents/Technical/RESULTADOS_MISTRAL_ENR.md)

**XLM-RoBERTa (Multilingual Transformer):**
- **Baseline (BSL)**: F1-Macro = 0.4350, Accuracy = 47.99% (~12 seg)
- **Enriched (ENR)**: F1-Macro = 0.3055, Accuracy = 46.13% (~28 seg)
- **Diferencia**: -0.1295 F1-Macro (-29.78%)
- **Análisis**: Modelo multilingüe preentrenado (278M parámetros). BSL requiere **feature extraction** (encoder congelado) para evitar overfitting dado el ratio crítico de 287,190:1 (params/ejemplos). Las features ontológicas se integran mediante **fusión tardía** (concatenación de vectores), lo que resulta en el **peor desempeño del proyecto**. La clase Neutro experimenta colapso total (F1=0.49 → 0.00, modelo nunca la predice). Contraste crítico con Mistral: prompt engineering (+1.96%) supera vastamente a fusión tardía (-29.78%).

**Resultados por clase (XLM-RoBERTa ENR):**
- Negativo: F1=0.27 (-3.2% vs BSL)
- Neutro: F1=0.00 (**COLAPSO TOTAL**, -100% vs BSL)
- Positivo: F1=0.65 (+21.1% vs BSL)

**Lección clave**: La **estrategia de integración** de features ontológicas es crítica. Prompt engineering (texto) funciona mejor que fusión tardía (vectores numéricos) en transformers.

**📖 Documentación**: [`Documents/Technical/RESULTADOS_XLMR_BSL.md`](Documents/Technical/RESULTADOS_XLMR_BSL.md) | [`Documents/Technical/RESULTADOS_XLMR_ENR.md`](Documents/Technical/RESULTADOS_XLMR_ENR.md)

#### Retrieval-Augmented Generation (RAG)

Los modelos RAG combinan recuperación de información con generación de lenguaje natural:

**LLaMA 3 con FAISS:**
- **Baseline (BSL)**: Generación directa con contexto limitado (~13 min)
- **Enriched (ENR)**: Recuperación semántica con vector database + features ontológicas (~13 min)
- **Análisis**: Indexación de posts relevantes en FAISS para aumentar contexto de predicción. Features ontológicas mejoran recuperación semántica (+6.62% reportado).

### Conclusiones Generales

**Desempeño por enfoque:**
- **Mejor modelo absoluto**: CNN 1D Baseline (F1=0.5512, 62.85% accuracy)
- **Mayor beneficio de ontología**: Mistral-7B ENR (+1.96% F1-Macro)
- **Peor integración ontológica**: XLM-RoBERTa ENR (-29.78% F1-Macro)

**Impacto de features ontológicas:**
1. ✅ **Positivo en LLMs con prompt engineering** (Mistral +1.96%)
2. ⚠️ **Marginal en CNNs con fusión** (CNN +0.27%)
3. ❌ **Negativo en transformers con fusión tardía** (XLM-R -29.78%)

**Factores limitantes:**
- Dataset pequeño (968 ejemplos de entrenamiento) limita severamente modelos grandes
- Desbalance de clases (50% Positivo, 35% Neutro, 15% Negativo)
- Estrategia de integración ontológica es más crítica que cantidad de features

**Recomendaciones:**
- **Para producción**: CNN 1D Baseline (mejor balance desempeño/velocidad)
- **Para investigación**: Mistral ENR (mejor aprovechamiento de ontología)
- **Evitar**: XLM-RoBERTa ENR (degradación severa con fusión tardía)

## Discusión

Los resultados deben interpretarse considerando el desbalance de clases y la naturaleza de los rasgos ontológicos. La métrica F1-macro es prioritaria para evaluar el balance entre clases.

## Ejecución del Proyecto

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

## Referencias

Las referencias completas se encuentran en `Documents/References/bibliography.md` con estilo numérico. Citas principales en este documento: TF-IDF [5], scikit-learn [4], OWL/SHACL [8][9], Reddit API [19][20].

## Mapa de documentación secundaria

| Categoría | Ubicación | Contenido principal |
|-----------|-----------|---------------------|
| Arquitectura | `Documents/Architecture/` | C4 overview, contenedores, secuencias (`architecture-overview.md`, `arquitectura-detallada.md`, `sequence-core-flows.md`) |
| Técnica | `Documents/Technical/` | EDA del dataset (silver), comparación de modelos, esquemas de datos (si aplica) |
| Operaciones | `Documents/Operations/` | Setup de entorno, despliegue, validación, ética, pruebas, troubleshooting |
| Referencias | `Documents/References/` | Bibliografía, nomenclatura de artifacts (propuesta, resumen visual, implementación), glosario |
| Ontología | `Documents/Ontology/` | Archivos OWL/TTL, shapes SHACL, módulos de ontología |
