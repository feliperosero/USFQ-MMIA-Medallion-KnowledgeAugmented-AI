# Guía de Testing

**Versión:** 1.0  
**Fecha:** 29 de Octubre, 2025

---

## 🧪 Tipos de Tests

### 1. **Smoke Tests** (Tests de Humo)
Validaciones rápidas para verificar que el pipeline básico funciona.

```bash
make smoke-test
```

**Qué valida:**
- ✅ Python 3.12+ instalado
- ✅ Dependencias en requirements.txt presentes
- ✅ Estructura de directorios correcta
- ✅ Variables de entorno configuradas
- ✅ Archivos silver.parquet existen

---

### 2. **Validation Tests** (Tests de Validación)

#### Validar Setup
```bash
make validate-setup
# O directamente:
python verify_setup.py
```

**Qué valida:**
- Python version
- Virtual environment activo
- Paquetes instalados (Polars, scikit-learn, RDFLib, etc.)
- Credenciales Reddit API

#### Validar Ingesta
```bash
make validate-ingest
# O directamente:
python validate_ingest_process.py
```

**Qué valida:**
- Archivos Bronze existen
- Schema correcto en parquet files
- Fechas válidas
- No hay duplicados en Bronze

---

### 3. **Unit Tests** (Futuro)

**Estructura propuesta:**
```
tests/
├── test_ingestion.py       # Tests de scrapers
├── test_silver_pipeline.py # Tests de limpieza
├── test_features.py        # Tests de feature engineering
└── test_models.py          # Tests de entrenamiento
```

**Ejecutar con pytest:**
```bash
pytest tests/ -v
```

---

## 📊 Validación de Datos

### Schema Validation
```python
import polars as pl

# Validar schema de silver.parquet
df = pl.read_parquet("data/silver/silver.parquet")

expected_columns = [
    "id", "title", "selftext", "author", "subreddit",
    "score", "num_comments", "created_utc", "language",
    "sentiment_label"
]

assert all(col in df.columns for col in expected_columns)
print("✅ Schema válido")
```

### Data Quality Checks
```python
# Verificar completitud
completeness = df.null_count().sum(axis=1) / len(df)
print(f"Completitud: {(1 - completeness) * 100:.2f}%")

# Verificar duplicados
duplicates = df.filter(pl.col("id").is_duplicated())
print(f"Duplicados: {len(duplicates)}")

# Verificar distribución de clases
print(df["sentiment_label"].value_counts())
```

---

## 🤖 Validación de Modelos

### Baseline Model Test
```python
import joblib
from sklearn.metrics import accuracy_score

# Cargar modelo
model = joblib.load("artifacts/logistic_regression_baseline.joblib")
vectorizer = joblib.load("artifacts/tfidf_vectorizer_baseline.joblib")

# Cargar test data
X_test = ["This is a test post"]
y_test = [1]

# Predecir
X_test_tfidf = vectorizer.transform(X_test)
y_pred = model.predict(X_test_tfidf)

# Validar
assert y_pred.shape == (1,)
print("✅ Modelo baseline funcional")
```

### Enriched Model Test
```python
# Similar al baseline pero con features ontológicas
model_enriched = joblib.load("artifacts/model_lr_enriched.joblib")
# ... (añadir 37 features ontológicas)
```

---

## 🛡️ Validación SHACL de Ontología

```bash
# Validar ontología contra shapes
python src/ontology/validate_shacl.py
```

**Output esperado:**
```
✅ Ontología cargada: 1,234 triples
✅ Shapes cargados: 45 restricciones
⚠️  18 violaciones detectadas
📄 Reporte: Documents/Technical/Ontology/Protege/validation_*.md
```

---

## 📈 Coverage (Futuro)

### Pytest Coverage
```bash
pytest --cov=src tests/ --cov-report=html
```

**Objetivo de coverage:**
- **Critical paths:** 80%+
- **Feature engineering:** 70%+
- **Utils:** 60%+

---

## 🔄 Tests en Notebooks

### Ejecutar notebooks como tests (papermill)
```bash
pip install papermill

papermill notebooks/01_silver_dataset_analysis.ipynb \
         outputs/executed_notebook.ipynb \
         --log-output
```

---

## 🚨 Error Handling Tests

### Test de Manejo de Errores
```python
import pytest

def test_reddit_api_timeout():
    """Verificar que timeout de Reddit API se maneja correctamente"""
    # ... implementar test
    pass

def test_invalid_parquet_schema():
    """Verificar que schema inválido lanza excepción"""
    # ... implementar test
    pass
```

---

## 📝 Checklist de Tests

Antes de cada commit:
- [ ] `make smoke-test` pasa
- [ ] `make validate-setup` pasa
- [ ] `make validate-ingest` pasa (si cambios en ingesta)
- [ ] Notebooks ejecutan sin errores
- [ ] Métricas de modelos son razonables (accuracy > 60%)

---

## 🔗 Enlaces Relacionados

- [Deployment](./deployment.md)
- [Environment Setup](./environment-setup.md)
- [Troubleshooting](./troubleshooting.md)

---

**Última actualización:** 29 de Octubre, 2025
