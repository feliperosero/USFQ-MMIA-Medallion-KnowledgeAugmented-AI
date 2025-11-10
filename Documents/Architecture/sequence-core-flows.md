# Secuencias de Flujos Core

**Versión:** 1.0  
**Fecha:** 29 de Octubre, 2025  
**Propósito:** Diagramas de secuencia para flujos críticos del sistema

---

## 🔄 Secuencia 1: Pipeline de Ingesta (Reddit → Bronze → Silver → Gold)

```mermaid
sequenceDiagram
    actor Investigador
    participant Make as Makefile
    participant Ing as Ingestion Module
    participant Reddit as Reddit API (PRAW)
    participant Bronze as Bronze Layer
    participant Silver as Silver Pipeline
    participant Features as Feature Engineering
    participant Onto as Ontología RRO
    participant Gold as Gold Layer

    Investigador->>Make: make all_once
    
    Note over Make,Ing: Fase 1: Ingesta
    Make->>Ing: make ingest
    Ing->>Reddit: Fetch posts (13 subreddits)
    Reddit-->>Ing: JSON responses
    Ing->>Ing: Parse + validate
    Ing->>Bronze: Write parquet files
    Bronze-->>Ing: Confirm write
    Ing-->>Make: ✅ Bronze layer ready
    
    Note over Make,Silver: Fase 2: Limpieza
    Make->>Silver: make silver
    Silver->>Bronze: Read raw parquet
    Bronze-->>Silver: Raw data (733k posts)
    Silver->>Silver: Clean text (URLs, mentions)
    Silver->>Silver: Detect language (ES/EN)
    Silver->>Silver: Deduplicate by ID
    Silver->>Silver: Validate schema
    Silver->>Silver: Write silver.parquet
    Silver-->>Make: ✅ Silver layer ready
    
    Note over Make,Gold: Fase 3: Enriquecimiento
    Make->>Features: make features
    Features->>Silver: Read silver.parquet
    Silver-->>Features: Clean data (733k posts)
    Features->>Features: TF-IDF vectorization (10k features)
    Features->>Onto: SPARQL queries (37 features)
    Onto-->>Features: Semantic features
    Features->>Features: Merge TF-IDF + ontology
    Features->>Gold: Write enriched_*.parquet
    Gold-->>Features: Confirm write
    Features-->>Make: ✅ Gold layer ready
    
    Make-->>Investigador: ✅ Pipeline completo
```

---

## 🤖 Secuencia 2: Entrenamiento de Modelos (Baseline vs Enriquecido)

```mermaid
sequenceDiagram
    actor Investigador
    participant Make as Makefile
    participant Train as Training Module
    participant Gold as Gold Layer
    participant SKL as scikit-learn
    participant Art as Artifacts

    Investigador->>Make: make predict
    
    Note over Train,SKL: Modelo Baseline
    Make->>Train: Train baseline (TF-IDF only)
    Train->>Gold: Load baseline data (50k posts)
    Gold-->>Train: Balanced dataset
    Train->>SKL: LogisticRegression.fit()
    SKL->>SKL: Train with class_weight='balanced'
    SKL-->>Train: Trained model
    Train->>Art: Save model_lr_baseline.joblib
    Train->>Art: Save metrics_baseline.json
    Train-->>Make: ✅ Baseline trained (98.47% acc)
    
    Note over Train,SKL: Modelo Enriquecido
    Make->>Train: Train enriched (TF-IDF + 37 onto features)
    Train->>Gold: Load enriched data (733k posts)
    Gold-->>Train: Imbalanced dataset (68.5% negative)
    Train->>SKL: LogisticRegression.fit()
    SKL->>SKL: Train with class_weight='balanced'
    SKL-->>Train: Trained model
    Train->>Art: Save model_lr_enriched.joblib
    Train->>Art: Save metrics_enriched.json
    Train-->>Make: ⚠️ Enriched trained (68.50% acc)
    
    Note over Train,Art: Comparación
    Make->>Train: make metrics
    Train->>Art: Load baseline metrics
    Train->>Art: Load enriched metrics
    Train->>Train: Compare accuracy, F1, ROC-AUC
    Train->>Train: Detect degradation (-29.97%)
    Train->>Art: Save scientific_diagnosis.json
    Train-->>Make: ✅ Comparison complete
    
    Make-->>Investigador: ✅ Models trained + compared
```

---

## 🔍 Secuencia 3: Inferencia y Evaluación

```mermaid
sequenceDiagram
    actor Investigador
    participant Notebook as Jupyter Notebook
    participant Art as Artifacts
    participant Model as Trained Model
    participant Data as Test Data
    participant Report as Reports

    Investigador->>Notebook: Open 02_gold_enriched_ir_tfidf.ipynb
    
    Note over Notebook,Model: Carga de Modelo
    Notebook->>Art: Load model_lr_enriched.joblib
    Art-->>Notebook: LogisticRegression object
    Notebook->>Art: Load tfidf_vectorizer_enriched.joblib
    Art-->>Notebook: TfidfVectorizer object
    
    Note over Notebook,Data: Preparación de Datos
    Notebook->>Data: Load test split (142k posts)
    Data-->>Notebook: X_test, y_test
    Notebook->>Model: vectorizer.transform(X_test)
    Model-->>Notebook: X_test_tfidf (10k features)
    
    Note over Notebook,Model: Predicción
    Notebook->>Model: model.predict(X_test_tfidf)
    Model-->>Notebook: y_pred (predictions)
    Notebook->>Model: model.predict_proba(X_test_tfidf)
    Model-->>Notebook: y_proba (probabilities)
    
    Note over Notebook,Report: Evaluación
    Notebook->>Notebook: Calculate accuracy, F1, ROC-AUC
    Notebook->>Notebook: Generate confusion matrix
    Notebook->>Notebook: Calculate per-class metrics
    Notebook->>Notebook: Detect class imbalance issues
    Notebook->>Report: Save eval_enriched_vs_baseline.md
    Report-->>Notebook: Confirm save
    
    Notebook-->>Investigador: 📊 Metrics displayed + report saved
```

---

## 🛡️ Secuencia 4: Validación SHACL de Ontología

```mermaid
sequenceDiagram
    actor Investigador
    participant Script as Validation Script
    participant RDF as RDFLib
    participant Onto as ontologia_reddit.ttl
    participant SHACL as PySHACL
    participant Shapes as shapes.ttl
    participant Report as Validation Report

    Investigador->>Script: python src/ontology/validate_shacl.py
    
    Note over Script,Onto: Carga de Ontología
    Script->>RDF: Load ontology
    RDF->>Onto: Read TTL file
    Onto-->>RDF: RDF graph (triples)
    RDF-->>Script: Ontology graph loaded
    
    Note over Script,Shapes: Carga de Shapes
    Script->>RDF: Load SHACL shapes
    RDF->>Shapes: Read shapes.ttl
    Shapes-->>RDF: Constraints graph
    RDF-->>Script: Shapes graph loaded
    
    Note over Script,SHACL: Validación
    Script->>SHACL: validate(ontology, shapes)
    SHACL->>SHACL: Check cardinality constraints
    SHACL->>SHACL: Check datatype constraints
    SHACL->>SHACL: Check value ranges
    SHACL->>SHACL: Check property paths
    SHACL-->>Script: Validation results (conforms: True/False)
    
    Note over Script,Report: Reporte
    Script->>Report: Generate validation_*.md
    Script->>Report: Write violations (if any)
    Script->>Report: Write summary statistics
    Report-->>Script: Confirm save
    
    Script-->>Investigador: ✅ Validation complete (18 violations)
```

---

## 🔗 Enlaces Relacionados

- [Arquitectura General](./architecture-overview.md)
- [Dataset SILVER (EDA)](../Technical/dataset-silver-eda.md)
- [Comparación de Modelos](../Technical/models-comparison.md)
- [Testing Guide](../Operations/testing-guide.md)

---

**Última actualización:** 29 de Octubre, 2025
