# Glosario de Términos

**Versión:** 1.0  
**Fecha:** 29 de Octubre, 2025  
**Propósito:** Definiciones de términos técnicos usados en el proyecto

---

## 📚 Términos de Arquitectura

### Medallion Architecture
**Definición:** Patrón de arquitectura de datos con tres capas: Bronze (crudo), Silver (limpio), Gold (enriquecido).  
**Uso en el proyecto:** `data/bronze/` → `data/silver/` → `data/gold/`

### ETL (Extract, Transform, Load)
**Definición:** Proceso de extracción de datos, transformación y carga en destino.  
**Uso en el proyecto:** PRAW extrae → Polars transforma → Parquet almacena

---

## 🤖 Términos de Machine Learning

### TF-IDF (Term Frequency - Inverse Document Frequency)
**Definición:** Métrica de relevancia de palabras en documentos. Penaliza palabras muy comunes.  
**Fórmula:** $\text{TF-IDF}(t,d) = \text{TF}(t,d) \times \log\frac{N}{\text{DF}(t)}$  
**Uso en el proyecto:** Vectorización de texto en baseline y enriquecido (5k-10k features).

### Logistic Regression
**Definición:** Modelo lineal para clasificación binaria/multiclase. Usa función sigmoid.  
**Uso en el proyecto:** Modelo base para baseline y enriquecido.

### F1-Score
**Definición:** Media armónica de precisión y recall. Útil en datasets desbalanceados.  
**Fórmula:** $F1 = 2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}$  
**Uso en el proyecto:** Métrica principal junto a accuracy.

### ROC-AUC (Area Under ROC Curve)
**Definición:** Métrica de discriminación. 1.0 = perfecto, 0.5 = azar.  
**Uso en el proyecto:** Baseline 99.66%, Enriquecido 62.46%.

### Class Imbalance
**Definición:** Desigualdad en cantidad de muestras por clase.  
**Uso en el proyecto:** 68.5% negativos vs 31.5% positivos en dataset SILVER.

### SMOTE (Synthetic Minority Over-sampling Technique)
**Definición:** Técnica de oversampling sintético para balancear clases.  
**Uso en el proyecto:** Recomendado para mejorar modelo enriquecido.

---

## 🌐 Términos de Web Semántica

### OWL (Web Ontology Language)
**Definición:** Lenguaje para definir ontologías (clases, propiedades, restricciones).  
**Uso en el proyecto:** `src/ontology/ontologia_reddit.ttl` (ontología RRO).

### RDF (Resource Description Framework)
**Definición:** Modelo de datos para representar conocimiento como triples (sujeto-predicado-objeto).  
**Uso en el proyecto:** RDFLib para leer/escribir ontología.

### SHACL (Shapes Constraint Language)
**Definición:** Lenguaje para validar grafos RDF contra restricciones (shapes).  
**Uso en el proyecto:** PySHACL valida ontología RRO contra `shapes.ttl`.

### SPARQL
**Definición:** Lenguaje de consulta para grafos RDF (similar a SQL).  
**Uso en el proyecto:** Consultas para extraer features ontológicas.

### Ontología
**Definición:** Representación formal de conocimiento de un dominio (clases, relaciones, restricciones).  
**Uso en el proyecto:** RRO (Reddit Representation Ontology) con 37 features.

### Razonador (Reasoner)
**Definición:** Motor de inferencia que deriva conocimiento implícito de ontología.  
**Uso en el proyecto:** OWLReady2 para razonamiento sobre RRO.

---

## 🔧 Términos de Ingeniería de Software

### Virtual Environment (venv)
**Definición:** Entorno aislado de Python con dependencias específicas.  
**Uso en el proyecto:** `.venv/` con Python 3.12 y requirements.txt.

### Makefile
**Definición:** Archivo de configuración para automatizar tareas con GNU Make.  
**Uso en el proyecto:** `make all_once`, `make ingest`, `make silver`, etc.

### Parquet
**Definición:** Formato columnar binario para almacenar datos eficientemente.  
**Uso en el proyecto:** Todos los datasets (Bronze, Silver, Gold) en Parquet con Snappy compression.

### Joblib
**Definición:** Biblioteca para serializar objetos Python (ej. modelos scikit-learn).  
**Uso en el proyecto:** `artifacts/*.joblib` (modelos, vectorizadores).

---

## 📊 Términos de Datos

### Feature Engineering
**Definición:** Proceso de crear nuevas variables (features) a partir de datos crudos.  
**Uso en el proyecto:** 37 features ontológicas (autor, subreddit, temporales, binarias).

### Train/Validation/Test Split
**Definición:** División de datos en conjuntos para entrenamiento, validación y prueba.  
**Uso en el proyecto:** 80% train, 10% validation, 10% test (stratified).

### Cross-Validation
**Definición:** Técnica de validación con múltiples particiones de datos.  
**Uso en el proyecto:** 5-fold cross-validation en modelo enriquecido.

### Stratified Split
**Definición:** División que preserva proporción de clases en cada subset.  
**Uso en el proyecto:** Usado en train/val/test split.

---

## 🌐 Términos de Reddit

### Subreddit
**Definición:** Comunidad temática en Reddit (ej. r/artificial, r/technology).  
**Uso en el proyecto:** 13 subreddits de IA y tecnología.

### Post
**Definición:** Publicación en Reddit (title + selftext).  
**Uso en el proyecto:** 733,607 posts extraídos.

### PRAW (Python Reddit API Wrapper)
**Definición:** Biblioteca Python para acceder a Reddit API.  
**Uso en el proyecto:** Módulo de ingesta (`src/ingestion/`).

### Karma
**Definición:** Puntaje de votos en Reddit (upvotes - downvotes).  
**Uso en el proyecto:** Feature `score` en dataset.

---

## 📈 Términos de NLP

### Tokenization
**Definición:** Proceso de dividir texto en palabras/tokens.  
**Uso en el proyecto:** TfidfVectorizer de scikit-learn.

### Stop Words
**Definición:** Palabras comunes sin valor semántico (ej. "the", "is", "a").  
**Uso en el proyecto:** Removidas por TfidfVectorizer (english).

### Language Detection
**Definición:** Identificación automática del idioma de un texto.  
**Uso en el proyecto:** spaCy detecta ES/EN en Silver pipeline.

### Named Entity Recognition (NER)
**Definición:** Extracción de entidades nombradas (personas, lugares, organizaciones).  
**Uso en el proyecto:** spaCy en feature engineering (experimental).

---

## 🔬 Términos de Evaluación

### Confusion Matrix
**Definición:** Tabla que muestra TP, TN, FP, FN de un clasificador.  
**Uso en el proyecto:** Generada en notebooks de evaluación.

### Precision
**Definición:** $\text{Precision} = \frac{TP}{TP + FP}$ (de las predicciones positivas, cuántas son correctas).  
**Uso en el proyecto:** Métrica por clase en modelos.

### Recall
**Definición:** $\text{Recall} = \frac{TP}{TP + FN}$ (de los positivos reales, cuántos detectamos).  
**Uso en el proyecto:** Métrica por clase en modelos.

### Overfitting
**Definición:** Modelo que memoriza datos de entrenamiento, no generaliza a test.  
**Uso en el proyecto:** Baseline posiblemente overfit (98.47% accuracy).

### Underfitting
**Definición:** Modelo demasiado simple, no captura patrones en datos.  
**Uso en el proyecto:** Enriquecido posiblemente underfit (68.50% accuracy).

---

## 🔗 Siglas y Abreviaciones

| Sigla | Significado | Contexto |
|-------|-------------|----------|
| **EDA** | Exploratory Data Analysis | Análisis de dataset SILVER |
| **RRO** | Reddit Representation Ontology | Ontología del proyecto |
| **TTL** | Turtle (Terse RDF Triple Language) | Formato de ontología |
| **CV** | Cross-Validation | Validación de modelos |
| **SKL** | scikit-learn | Biblioteca ML |
| **PTL** | PyTorch Lightning | Framework DL |
| **API** | Application Programming Interface | Reddit API |

---

## 🔗 Enlaces Relacionados

- [Bibliografía](./bibliography.md)
- [Arquitectura General](../Architecture/architecture-overview.md)
- [Dataset SILVER](../Technical/dataset-silver-eda.md)

---

**Última actualización:** 29 de Octubre, 2025
