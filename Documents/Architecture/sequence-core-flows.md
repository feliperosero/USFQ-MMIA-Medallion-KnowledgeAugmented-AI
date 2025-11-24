# Secuencias de Flujos Core

**Proyecto**: Análisis de Sentimiento sobre Inteligencia Artificial en Reddit  
**Versión:** 2.0  
**Fecha:** 23 de Noviembre, 2025  
**Propósito:** Diagramas de secuencia Mermaid para flujos críticos del sistema

---

## Resumen Ejecutivo

Este documento ilustra mediante diagramas de secuencia los 4 flujos operacionales más importantes del sistema:

1. **Pipeline de Ingesta**: Extracción desde Reddit hasta generación de dataset Gold enriquecido
2. **Entrenamiento de Modelos**: Proceso de training y comparación Baseline vs Enriched
3. **Inferencia y Evaluación**: Predicción sobre test set y generación de métricas
4. **Validación SHACL**: Verificación de integridad semántica de la ontología OWL

Cada diagrama muestra actores, componentes, interacciones temporales y puntos de decisión críticos del sistema.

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
    Bronze-->>Silver: Raw data (35,855 posts)
    Silver->>Silver: Clean text (URLs, mentions)
    Silver->>Silver: Normalize whitespace
    Silver->>Silver: Deduplicate by post_id
    Silver->>Silver: Process timestamps
    Silver->>Silver: Validate schema (88 columns)
    Silver->>Silver: Write silver.parquet (Snappy compression)
    Silver-->>Make: ✅ Silver layer ready (35,855 posts × 88 cols)
    
    Note over Make,Gold: Fase 3: Enriquecimiento (solo posts etiquetados)
    Make->>Features: Open ENR_GLD_enrichment_01.ipynb
    Features->>Silver: Read silver.parquet + gold_labels.csv
    Silver-->>Features: 1,614 labeled posts
    Features->>Features: Initialize OntologyEnricher (load 4 TTL modules)
    Features->>Features: TF-IDF vectorization (5k-10k features)
    Features->>Onto: SPARQL queries (10 domain concepts)
    Features->>Onto: Regex patterns (4 emotions + 3 modifiers)
    Onto-->>Features: 37 ontological features
    Features->>Features: Compute 20 aggregate metrics
    Features->>Features: Merge TF-IDF + ontology (84.74% sparsity)
    Features->>Gold: Write gold_enriched.parquet (1,614 × 127 cols)
    Gold-->>Features: Confirm write
    Features-->>Make: ✅ Gold layer ready (91.76% coverage)
    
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

    Investigador->>Make: Open BSL_ML_gld_tfidf_lr_01.ipynb
    
    Note over Train,SKL: Modelo Baseline (solo TF-IDF + metadata)
    Make->>Train: Train baseline
    Train->>Gold: Load gold_labels.csv (1,614 posts)
    Gold-->>Train: Split: 968 train / 323 val / 323 test
    Train->>SKL: TfidfVectorizer(max_features=10000).fit_transform()
    SKL-->>Train: X_train_tfidf (968 × 10000)
    Train->>SKL: LogisticRegression(class_weight='balanced').fit()
    SKL->>SKL: Train on imbalanced data (15% Neg, 34.8% Neut, 50.2% Pos)
    SKL-->>Train: Trained baseline model
    Train->>Art: Save BSL_model_gld_tfidf_lr_v01.joblib
    Train->>Art: Save BSL_metric_gld_tfidf_lr_v01.json
    Train-->>Make: ✅ Baseline trained (F1-macro=0.5743, 60.68% acc)
    
    Note over Train,SKL: Modelo Enriquecido (TF-IDF + 37 features ontológicas)
    Make->>Train: Open ENR_ML_gld_tfidf_lr_01.ipynb
    Train->>Gold: Load gold_enriched.parquet (1,614 posts × 127 cols)
    Gold-->>Train: Same split: 968 train / 323 val / 323 test
    Train->>SKL: TfidfVectorizer + OntologyEnricher features
    SKL-->>Train: X_train_enriched (968 × 10037 features, 84.74% sparse)
    Train->>SKL: LogisticRegression(class_weight='balanced').fit()
    SKL->>SKL: Train with ontology features
    SKL-->>Train: Trained enriched model
    Train->>Art: Save ENR_model_gld_tfidf_lr_v01.joblib
    Train->>Art: Save ENR_metric_gld_tfidf_lr_v01.json
    Train-->>Make: ✅ Enriched trained (F1-macro=0.5857, 61.90% acc)
    
    Note over Train,Art: Comparación Científica
    Make->>Train: Compare metrics
    Train->>Art: Load BSL metrics (F1=0.5743)
    Train->>Art: Load ENR metrics (F1=0.5857)
    Train->>Train: Calculate Δ F1-macro = +0.0114 (+1.99%)
    Train->>Train: Analyze per-class improvements (Neg: 0.00→0.27)
    Train->>Art: Save CMP_metric_gld_enr_vs_bsl_v01.json
    Train-->>Make: ✅ Comparison complete (+1.99% improvement)
    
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

    Investigador->>Notebook: Open ENR_ML_gld_tfidf_lr_01.ipynb
    
    Note over Notebook,Model: Carga de Artefactos
    Notebook->>Art: Load ENR_model_gld_tfidf_lr_v01.joblib
    Art-->>Notebook: LogisticRegression trained model
    Notebook->>Art: Load ENR_vec_gld_tfidf_v01.joblib
    Art-->>Notebook: TfidfVectorizer fitted object
    Notebook->>Art: Load ENR_fe_gld_ontology_extractor_v01.joblib
    Art-->>Notebook: OntologyEnricher instance
    
    Note over Notebook,Data: Preparación de Test Set
    Notebook->>Data: Load test split (323 posts, 20% holdout)
    Data-->>Notebook: X_test (text), y_test (labels)
    Notebook->>Model: vectorizer.transform(X_test)
    Model-->>Notebook: X_test_tfidf (323 × 10000)
    Notebook->>Model: enricher.enrich_dataset(X_test)
    Model-->>Notebook: X_test_ontology (323 × 37, 84.74% sparse)
    Notebook->>Notebook: Concatenate [X_tfidf || X_ontology]
    Notebook->>Notebook: X_test_final (323 × 10037 features)
    
    Note over Notebook,Model: Predicción
    Notebook->>Model: model.predict(X_test_final)
    Model-->>Notebook: y_pred (323 predictions)
    Notebook->>Model: model.predict_proba(X_test_final)
    Model-->>Notebook: y_proba (323 × 3 probabilities)
    
    Note over Notebook,Report: Evaluación
    Notebook->>Notebook: accuracy_score(y_test, y_pred) = 61.90%
    Notebook->>Notebook: f1_score(macro) = 0.5857
    Notebook->>Notebook: confusion_matrix (per-class F1: Neg=0.27, Neut=0.59, Pos=0.91)
    Notebook->>Notebook: classification_report (precision, recall, F1 per class)
    Notebook->>Notebook: Compare vs BSL (Δ F1 = +1.99%)
    Notebook->>Report: Save ENR_metric_gld_tfidf_lr_v01.json
    Report-->>Notebook: Metrics saved
    
    Notebook-->>Investigador: 📊 F1-macro=0.5857 (+1.99% vs BSL), Negativo detectado (F1=0.27)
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

    Investigador->>Script: Open ENR_GLD_enrichment_validation_01.ipynb
    
    Note over Script,Onto: Carga de Ontología Modular
    Script->>RDF: Initialize RDFLib Graph()
    RDF->>Onto: Parse rr-core.ttl (base classes)
    RDF->>Onto: Parse rr-domain.ttl (10 concepts)
    RDF->>Onto: Parse rr-sentiment.ttl (4 emotions + 3 modifiers)
    RDF->>Onto: Parse rr-shapes.ttl (SHACL constraints)
    Onto-->>RDF: Unified RDF graph (750 triples)
    RDF-->>Script: Ontology graph loaded (4 modules merged)
    
    Note over Script,Shapes: Carga de SHACL Constraints
    Script->>RDF: Extract shapes from rr-shapes.ttl
    RDF->>Shapes: Read constraint definitions:
    Shapes->>Shapes: sh:minCount, sh:maxCount (cardinality)
    Shapes->>Shapes: sh:datatype (type validation)
    Shapes->>Shapes: sh:pattern (regex patterns)
    Shapes->>Shapes: sh:class (class membership)
    Shapes-->>RDF: SHACL shapes graph
    RDF-->>Script: Shapes graph loaded
    
    Note over Script,SHACL: Validación Automática
    Script->>SHACL: pyshacl.validate(data_graph=ontology, shacl_graph=shapes)
    SHACL->>SHACL: Validate 119 SKOS mappings
    SHACL->>SHACL: Check cardinality (skos:prefLabel exactly 1)
    SHACL->>SHACL: Check datatype (xsd:string for labels)
    SHACL->>SHACL: Check domain/range constraints
    SHACL->>SHACL: Verify concept hierarchies
    SHACL-->>Script: (conforms=True, violations=0, warnings=0)
    
    Note over Script,Report: Reporte de Validación
    Script->>Report: Generate validation summary
    Script->>Report: Log: "✅ Ontology conforms to SHACL shapes"
    Script->>Report: Statistics: 750 triples, 119 SKOS mappings, 0 violations
    Script->>Report: Coverage: 91.76% posts with ≥1 ontological feature
    Report-->>Script: Report saved
    
    Script-->>Investigador: ✅ Ontology validated successfully (0 violations, 91.76% coverage)
```

---

## 🔗 Enlaces Relacionados

- [Arquitectura General](./architecture-overview.md)
- [Dataset SILVER (EDA)](../Technical/dataset-silver-eda.md)
- [Comparación de Modelos](../Technical/models-comparison.md)
- [Testing Guide](../Operations/testing-guide.md)

---

**Última actualización:** 29 de Octubre, 2025
