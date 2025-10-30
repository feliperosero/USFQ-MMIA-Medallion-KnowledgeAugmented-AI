# Arquitectura General del Sistema

**Versión:** 1.0  
**Fecha:** 29 de Octubre, 2025  
**Propósito:** Documentación arquitectónica siguiendo modelo C4 (Context → Containers)

---

## 📊 Diagrama de Contexto (C4 Nivel 1)

```mermaid
C4Context
    title Contexto del Sistema: Análisis de Sentimiento en Reddit

    Person(researcher, "Investigador", "Usuario que analiza sentimientos en posts de Reddit")
    
    System(sentiment_system, "Sistema de Análisis de Sentimiento", "Pipeline automatizado de extracción, enriquecimiento y predicción de sentimientos en posts de Reddit")
    
    System_Ext(reddit_api, "Reddit API", "API pública de Reddit (PRAW)")
    System_Ext(ontology_db, "Ontología RRO", "Base de conocimiento OWL con clases, propiedades y restricciones SHACL")
    
    Rel(researcher, sentiment_system, "Ejecuta pipeline, consulta métricas", "make, notebooks")
    Rel(sentiment_system, reddit_api, "Extrae posts", "PRAW")
    Rel(sentiment_system, ontology_db, "Enriquece features", "RDFLib, SPARQL")
```

**Descripción:**
- **Investigador:** Usuario final que ejecuta el pipeline para entrenar modelos y analizar resultados
- **Sistema de Análisis:** Pipeline completo desde ingesta hasta predicción (este repositorio)
- **Reddit API:** Fuente de datos públicos vía PRAW (Python Reddit API Wrapper)
- **Ontología RRO:** Repositorio de conocimiento sobre estructura de Reddit (OWL + SHACL)

---

## 🏗️ Diagrama de Contenedores (C4 Nivel 2)

```mermaid
C4Container
    title Contenedores del Sistema: Componentes Principales

    Person(researcher, "Investigador")

    Container_Boundary(sentiment_system, "Sistema de Análisis de Sentimiento") {
        Container(ingestion, "Módulo de Ingesta", "Python, PRAW", "Extrae posts de Reddit y almacena en Bronze")
        Container(silver_pipeline, "Pipeline SILVER", "Python, Polars, DuckDB", "Limpia, detecta idioma, deduplica y genera dataset optimizado")
        Container(feature_eng, "Ingeniería de Características", "Python, RDFLib, scikit-learn", "Extrae TF-IDF + 37 features ontológicas")
        Container(ml_models, "Modelos de ML", "scikit-learn, PyTorch Lightning", "Entrena baseline y enriquecido, genera métricas")
        Container(evaluation, "Evaluación y Comparación", "Python, Matplotlib", "Compara modelos, genera reportes científicos")
        
        ContainerDb(bronze_data, "Bronze Layer", "Parquet", "Posts crudos por subreddit")
        ContainerDb(silver_data, "Silver Layer", "Parquet", "Dataset limpio y optimizado (733k posts)")
        ContainerDb(gold_data, "Gold Layer", "Parquet", "Datasets enriquecidos con features ontológicas")
        ContainerDb(artifacts, "Artifacts", "Joblib, JSON", "Modelos entrenados, métricas, vectorizadores")
    }
    
    System_Ext(reddit_api, "Reddit API")
    System_Ext(ontology_rro, "Ontología RRO")

    Rel(researcher, ingestion, "Ejecuta", "make ingest")
    Rel(researcher, silver_pipeline, "Ejecuta", "make silver")
    Rel(researcher, feature_eng, "Ejecuta", "make features")
    Rel(researcher, ml_models, "Entrena modelos", "make predict")
    Rel(researcher, evaluation, "Consulta métricas", "notebooks")
    
    Rel(ingestion, reddit_api, "Extrae posts", "PRAW")
    Rel(ingestion, bronze_data, "Escribe", "Parquet")
    Rel(silver_pipeline, bronze_data, "Lee", "Polars")
    Rel(silver_pipeline, silver_data, "Escribe", "Parquet")
    Rel(feature_eng, silver_data, "Lee", "Polars")
    Rel(feature_eng, ontology_rro, "Consulta", "SPARQL")
    Rel(feature_eng, gold_data, "Escribe", "Parquet")
    Rel(ml_models, gold_data, "Lee", "Polars")
    Rel(ml_models, artifacts, "Guarda", "Joblib")
    Rel(evaluation, artifacts, "Lee", "JSON")
```

**Componentes Clave:**

### 1. **Módulo de Ingesta**
- **Tecnologías:** Python 3.12, PRAW 7.7.1
- **Responsabilidad:** Extracción de posts de 13 subreddits vía Reddit API
- **Output:** Archivos Parquet en `data/bronze/{subreddit}/`
- **Ejecución:** `make ingest` o `python src/ingestion/reddit_scraper.py`

### 2. **Pipeline SILVER**
- **Tecnologías:** Polars 1.9.0, DuckDB 1.1.0, spaCy 3.7+
- **Responsabilidad:** 
  - Limpieza de texto (URLs, menciones, caracteres especiales)
  - Detección de idioma (ES/EN)
  - Deduplicación por `id`
  - Normalización y validación
- **Output:** `data/silver/silver.parquet` (733,607 posts × 129 columnas)
- **Ejecución:** `make silver` o notebooks `01_silver_dataset_analysis.ipynb`

### 3. **Ingeniería de Características**
- **Tecnologías:** scikit-learn 1.4.2, RDFLib 7.0+, OWLReady2 0.46+
- **Responsabilidad:**
  - TF-IDF vectorization (5k-10k features)
  - Extracción de 37 features ontológicas (autor, subreddit, temporales, binarias)
  - Normalización y escalado
- **Output:** `data/gold/enriched_*.parquet`
- **Ejecución:** `make features` o notebooks `02_gold_enriched_ir_tfidf.ipynb`

### 4. **Modelos de ML**
- **Tecnologías:** scikit-learn (LogisticRegression), PyTorch Lightning
- **Modelos:**
  - **Baseline:** TF-IDF (5k) + LogReg → 98.47% accuracy (50k posts balanceados)
  - **Enriquecido:** TF-IDF (10k) + 37 features onto + LogReg → 68.50% accuracy (733k posts reales)
- **Output:** `artifacts/model_*.joblib`, `artifacts/metrics_*.json`
- **Ejecución:** `make predict` o notebooks específicos

### 5. **Evaluación y Comparación**
- **Tecnologías:** Matplotlib, seaborn, Pandas
- **Responsabilidad:**
  - Comparación baseline vs enriquecido
  - Diagnóstico científico (degradación, desbalance, ruido)
  - Generación de reportes en Markdown y JSON
- **Output:** `reports/eval_enriched_vs_baseline.md`, `artifacts/scientific_diagnosis_*.json`
- **Ejecución:** Notebooks `02_gold_enriched_ir_tfidf.ipynb`

---

## 🔄 Arquitectura de Datos (Medallion)

```mermaid
graph LR
    A[Reddit API] -->|PRAW| B[Bronze Layer]
    B -->|Polars + Limpieza| C[Silver Layer]
    C -->|RDFLib + TF-IDF| D[Gold Layer]
    D -->|scikit-learn| E[Artifacts]
    
    B -->|Parquet Crudo| B1[733k posts<br/>Por subreddit]
    C -->|Parquet Optimizado| C1[silver.parquet<br/>129 columnas]
    D -->|Parquet Enriquecido| D1[enriched_*.parquet<br/>10,037 features]
    E -->|Joblib + JSON| E1[Modelos + Métricas]

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#ff9,stroke:#333,stroke-width:2px
    style C fill:#9f9,stroke:#333,stroke-width:2px
    style D fill:#99f,stroke:#333,stroke-width:2px
    style E fill:#f99,stroke:#333,stroke-width:2px
```

**Capas:**

1. **Bronze (Raw):** Datos crudos extraídos de Reddit sin transformaciones
2. **Silver (Cleaned):** Datos limpios, deduplicados, con idioma detectado
3. **Gold (Enriched):** Datos enriquecidos con features ontológicas y TF-IDF
4. **Artifacts:** Modelos entrenados, métricas, vectorizadores, metadatos

---

## 🛠️ Stack Tecnológico

### Lenguaje y Runtime
- **Python:** 3.12 (virtual environment con `.venv`)
- **Package Manager:** pip (requirements.txt)

### Data Processing
- **Polars:** 1.9.0 (DataFrame lazy evaluation)
- **Pandas:** 2.2.0 (legacy compatibility)
- **DuckDB:** 1.1.0 (SQL analítico)
- **NumPy:** 1.26.0 (arrays numéricos)

### Machine Learning
- **scikit-learn:** 1.4.2 (modelos clásicos)
- **PyTorch:** 2.1.0 + Lightning 2.1.0 (deep learning experimental)

### Ontology & Semantic Web
- **RDFLib:** 7.0+ (lectura/escritura RDF)
- **OWLReady2:** 0.46+ (razonamiento OWL)
- **PySHACL:** 0.25+ (validación SHACL)

### Data Storage
- **Apache Parquet:** Formato columnar con compresión Snappy
- **Joblib:** Serialización de modelos scikit-learn

### NLP
- **spaCy:** 3.7+ (detección de idioma, NER)
- **transformers:** 4.35+ (BERT, RoBERTa - experimental)

### Reddit API
- **PRAW:** 7.7.1 (Python Reddit API Wrapper)

### Notebooks & Visualization
- **JupyterLab:** 4.2.0
- **Matplotlib:** 3.8+
- **seaborn:** 0.13+

---

## 📂 Estructura de Directorios

```
tesis-analisis-sentimantal-reddit-v2/
│
├── data/                       # Medallion architecture
│   ├── bronze/                 # Datos crudos por subreddit
│   ├── silver/                 # Dataset limpio (silver.parquet)
│   └── gold/                   # Datasets enriquecidos
│
├── src/                        # Código fuente
│   ├── ingestion/              # Scrapers de Reddit
│   ├── processing/             # Limpieza y transformación
│   ├── features/               # Feature engineering
│   ├── models/                 # Entrenamiento y predicción
│   ├── evaluation/             # Métricas y comparación
│   └── ontology/               # Manejo de RRO
│
├── artifacts/                  # Modelos y métricas
│   ├── model_*.joblib          # Modelos entrenados
│   ├── metrics_*.json          # Métricas de evaluación
│   ├── tfidf_vectorizer_*.joblib
│   └── ontology_enricher.joblib
│
├── notebooks/                  # Análisis exploratorio
│   ├── 01_silver_dataset_analysis.ipynb
│   ├── 01_gold_baseline_ir_tfidf_v2.ipynb
│   ├── 02_gold_enriched_ir_tfidf.ipynb
│   └── 03_gold_ontology_viz.ipynb
│
├── Documents/                  # Documentación categorizada
│   ├── Functional/             # Requisitos y casos de uso
│   ├── Technical/              # Schemas, datasets, modelos
│   ├── Architecture/           # Diagramas y diseño (este doc)
│   ├── Operations/             # Deployment y testing
│   └── References/             # Glosario y bibliografía
│
├── Makefile                    # Automatización del pipeline
├── requirements.txt            # Dependencias Python
└── README.md                   # Documentación principal
```

---

## 🚀 Flujo de Ejecución

### Pipeline Completo (`make all_once`)

```mermaid
sequenceDiagram
    participant User
    participant Makefile
    participant Ingest as Ingestion Module
    participant Silver as Silver Pipeline
    participant Features as Feature Engineering
    participant Models as ML Models
    participant Eval as Evaluation

    User->>Makefile: make all_once
    Makefile->>Ingest: make ingest
    Ingest->>Ingest: Extract posts (PRAW)
    Ingest-->>Makefile: Bronze parquet files
    
    Makefile->>Silver: make silver
    Silver->>Silver: Clean, detect lang, dedupe
    Silver-->>Makefile: silver.parquet
    
    Makefile->>Features: make features
    Features->>Features: TF-IDF + ontology
    Features-->>Makefile: enriched_*.parquet
    
    Makefile->>Models: make predict
    Models->>Models: Train baseline + enriched
    Models-->>Makefile: models + metrics
    
    Makefile->>Eval: make metrics
    Eval->>Eval: Compare models
    Eval-->>User: reports + artifacts
```

### Comandos Individuales

| Comando | Descripción | Output |
|---------|-------------|--------|
| `make validate-setup` | Valida entorno Python y dependencias | Logs en terminal |
| `make ingest` | Extrae posts de Reddit → Bronze | `data/bronze/{subreddit}/*.parquet` |
| `make silver` | Limpia y optimiza → Silver | `data/silver/silver.parquet` |
| `make features` | Enriquece con ontología → Gold | `data/gold/enriched_*.parquet` |
| `make predict` | Entrena modelos baseline + enriched | `artifacts/model_*.joblib` |
| `make metrics` | Genera métricas y comparaciones | `artifacts/metrics_*.json` |
| `make smoke-test` | Ejecuta tests de humo | Exit code 0/1 |
| `make all_once` | Pipeline completo (todas las fases) | Todos los outputs |

---

## 🔐 Seguridad y Configuración

### Variables de Entorno
- **Reddit API:** Credenciales en `.env` (no trackeado en git)
  - `REDDIT_CLIENT_ID`
  - `REDDIT_CLIENT_SECRET`
  - `REDDIT_USER_AGENT`

### Gestión de Secretos
- ✅ `.env` en `.gitignore`
- ✅ Template en `.env.example` con valores dummy
- ⚠️ Credenciales personales NO deben commitearse

---

## 📊 Métricas de Sistema

| Aspecto | Valor |
|---------|-------|
| **Dataset SILVER** | 733,607 posts × 129 columnas |
| **Subreddits** | 13 (artificial, technology, etc.) |
| **Fecha de datos** | Agosto-Septiembre 2025 |
| **Baseline accuracy** | 98.47% (50k posts balanceados) |
| **Enriched accuracy** | 68.50% (733k posts reales) |
| **Features ontológicas** | 37 (autor, subreddit, temporales, binarias) |
| **TF-IDF max features** | 10,000 términos |
| **Tiempo pipeline completo** | ~60-90 minutos |

---

## 🔗 Enlaces Relacionados

- **Documentación técnica:**
  - [Dataset SILVER (EDA)](../Technical/dataset-silver-eda.md)
  - [Comparación de Modelos](../Technical/models-comparison.md)
  - [Schemas de Datos](../Technical/data-schemas.md)
  
- **Arquitectura:**
  - [Secuencias de Flujos Core](./sequence-core-flows.md)
  - [Deployment](../Operations/deployment.md)
  - [Arquitectura Detallada (Ontología)](./arquitectura-detallada.md)

- **Referencias:**
  - [Glosario de Términos](../References/glossary.md)
  - [Bibliografía](../References/bibliography.md)

---

**Mantenido por:** Equipo de Análisis de Sentimiento Reddit  
**Última actualización:** 29 de Octubre, 2025  
**Versión:** 1.0
