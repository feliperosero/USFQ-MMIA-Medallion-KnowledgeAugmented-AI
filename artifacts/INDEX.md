# 📦 Índice de Artifacts del Proyecto

**Última actualización:** 10 de Noviembre, 2025
**Proyecto:** Análisis de Sentimientos en Reddit con Enriquecimiento Ontológico

---

## 📊 Resumen General

| Enfoque | Total Artifacts | Tamaño Total | Notebooks |
|---------|----------------|--------------|-----------|
| **BSL** (Baseline) | 10 archivos | ~1.1 MB | `BSL_ML_gld_tfidf_lr_01.ipynb` |
| **ENR** (Enriched) | ~15 archivos | ~2.5 MB | `ENR_ML_gld_tfidf_lr_01.ipynb` |
| **CMP** (Comparison) | ~5 archivos | ~50 KB | Varios |
| **GEN** (Generic) | ~3 archivos | ~20 KB | Compartidos |
| **SHARED** | - | - | Artifacts compartidos |

---

## 🗂️ Estructura de Directorios

```
artifacts/
├── BSL/                    # Baseline artifacts
│   ├── models/             # Modelos ML/DL
│   ├── vectorizers/        # TF-IDF, embeddings
│   ├── metrics/            # Métricas de evaluación
│   ├── configs/            # Configuraciones y metadata
│   └── splits/             # Divisiones train/val/test
│
├── ENR/                    # Enriched artifacts
│   ├── models/
│   ├── vectorizers/
│   ├── feature_engineering/  # Extractores, enriquecedores
│   ├── pipelines/
│   ├── metrics/
│   ├── configs/
│   └── data/
│
├── CMP/                    # Comparaciones BSL vs ENR
│   ├── metrics/
│   └── viz/
│
├── GEN/                    # Artifacts genéricos compartidos
│   └── splits/
│
└── SHARED/                 # Artifacts compartidos entre enfoques
    └── configs/
```

---

## 📁 BSL (Baseline) - TF-IDF + Logistic Regression

**Documentación:** [`BSL/README.md`](BSL/README.md)
**Notebook:** `notebooks/BSL_ML_gld_tfidf_lr_01.ipynb`
**Dataset:** 1614 muestras etiquetadas (train: 968, val: 323, test: 323)

### Artifacts Generados

| Archivo | Categoría | Tamaño | Descripción |
|---------|-----------|--------|-------------|
| `BSL/models/BSL_model_gld_tfidf_lr_v01.joblib` | model | 118 KB | Logistic Regression entrenado |
| `BSL/vectorizers/BSL_vec_gld_tfidf_v01.joblib` | vec | 904 KB | TF-IDF vectorizer (5000 features) |
| `BSL/metrics/BSL_metric_gld_performance_v01.json` | metric | 148 B | Métricas de validación |
| `BSL/metrics/BSL_metric_gld_basic_v01.json` | metric | 2.1 KB | Métricas completas (calibrado) |
| `BSL/configs/BSL_config_gld_class_weights_v01.json` | config | 83 B | Pesos de clase (balanceo) |
| `BSL/configs/BSL_config_gld_label_map_v01.json` | config | 58 B | Mapeo de labels |
| `BSL/configs/BSL_config_gld_model_info_v01.json` | config | 307 B | Metadata del modelo |
| `BSL/splits/BSL_split_gld_train_val_test_v01.joblib` | split | 13 KB | Índices de splits |

**Métricas (Test - Calibrado):**
- Accuracy: 0.8483
- F1-macro: 0.3060
- AUC-macro: 0.8880

---

## 📁 ENR (Enriched) - TF-IDF + Ontology + Logistic Regression

**Documentación:** [`ENR/README.md`](ENR/README.md) *(pendiente)*
**Notebook:** `notebooks/ENR_ML_gld_tfidf_lr_01.ipynb`
**Dataset:** Mismo que BSL + features ontológicas

### Artifacts Principales

| Archivo | Categoría | Descripción |
|---------|-----------|-------------|
| `ENR/models/ENR_model_gld_tfidf_lr_v01.joblib` | model | LR con features enriquecidas |
| `ENR/vectorizers/ENR_vec_gld_tfidf_v01.joblib` | vec | TF-IDF enriquecido |
| `ENR/feature_engineering/ENR_fe_gld_ontology_extractor_v01.joblib` | fe | Extractor ontológico |
| `ENR/feature_engineering/ENR_fe_gld_ontology_enricher_v01.joblib` | fe | Enriquecedor semántico |
| `ENR/pipelines/ENR_pipeline_gld_tfidf_lr_v01.joblib` | pipeline | Pipeline completo |
| `ENR/metrics/ENR_metric_gld_performance_v01.json` | metric | Métricas de rendimiento |
| `ENR/configs/ENR_config_gld_metadata_v01.json` | config | Metadata enriquecida |
| `ENR/data/ENR_data_gld_ontology_coverage_v01.json` | data | Cobertura ontológica |

---

## 📁 CMP (Comparison) - Análisis Comparativo

**Documentación:** [`CMP/README.md`](CMP/README.md) *(pendiente)*
**Propósito:** Comparar rendimiento de BSL vs ENR

### Artifacts Principales

| Archivo | Categoría | Descripción |
|---------|-----------|-------------|
| `CMP/metrics/CMP_metric_gld_bsl_vs_enr_v01.json` | metric | Comparación de métricas |
| `CMP/metrics/CMP_metric_gld_diagnosis_v01.json` | metric | Diagnóstico científico |
| `CMP/viz/CMP_viz_gld_performance_comparison_v01.png` | viz | Gráfico comparativo |

---

## 📁 GEN (Generic) - Artifacts Genéricos

**Propósito:** Artifacts compartidos entre enfoques

### Artifacts Principales

| Archivo | Categoría | Descripción |
|---------|-----------|-------------|
| `GEN/splits/GEN_split_gld_reddit_indices_v01.joblib` | split | Splits compartidos |
| `GEN/configs/GEN_config_gld_label_map_v01.json` | config | Label map global |

---

## 📋 Nomenclatura Estándar

Todos los artifacts siguen el formato:

```
{ENFOQUE}_{CATEGORIA}_{LAYER}_{NOMBRE}_{VERSION}.{EXT}
```

### Prefijos de Enfoque

| Prefijo | Significado | Uso |
|---------|-------------|-----|
| **BSL** | Baseline | Modelo sin enriquecimiento |
| **ENR** | Enriched | Modelo con ontología |
| **CMP** | Comparison | Comparaciones BSL vs ENR |
| **GEN** | Generic | Artifacts compartidos |
| **SUM** | Summary | Resúmenes ejecutivos |
| **EXP** | Experimental | Pruebas temporales |

### Categorías

| Categoría | Significado | Extensión |
|-----------|-------------|-----------|
| **model** | Modelos ML/DL | `.joblib`, `.pt` |
| **vec** | Vectorizadores | `.joblib` |
| **fe** | Feature Engineering | `.joblib` |
| **pipeline** | Pipelines completos | `.joblib` |
| **metric** | Métricas y evaluaciones | `.json` |
| **config** | Configuraciones | `.json`, `.joblib` |
| **split** | Divisiones de datos | `.joblib`, `.npy` |
| **data** | Datasets procesados | `.csv`, `.json`, `.parquet` |
| **viz** | Visualizaciones | `.png`, `.pdf`, `.html` |

### Layers

| Layer | Significado |
|-------|-------------|
| **slv** | Silver (datos procesados) |
| **gld** | Gold (datos anotados) |

---

## 🔄 Workflow de Artifacts

### 1. Generación (Training)

```mermaid
graph LR
    A[Silver Data] --> B[Preprocessing]
    B --> C[Gold Labels]
    C --> D[Train/Val/Test Split]
    D --> E[BSL Pipeline]
    D --> F[ENR Pipeline]
    E --> G[BSL Artifacts]
    F --> H[ENR Artifacts]
    G --> I[Comparison]
    H --> I
    I --> J[CMP Artifacts]
```

### 2. Inferencia (Production)

```python
# Cargar artifacts BSL
model = joblib.load("artifacts/BSL/models/BSL_model_gld_tfidf_lr_v01.joblib")
vectorizer = joblib.load("artifacts/BSL/vectorizers/BSL_vec_gld_tfidf_v01.joblib")

# Vectorizar texto
X_tfidf = vectorizer.transform(texts)

# Predecir
predictions = model.predict(X_tfidf)
probabilities = model.predict_proba(X_tfidf)
```

---

## 📈 Métricas Comparativas

| Métrica | BSL | ENR | Mejora |
|---------|-----|-----|--------|
| **Accuracy** | 0.8483 | TBD | - |
| **F1-macro** | 0.3060 | TBD | - |
| **AUC-macro** | 0.8880 | TBD | - |
| **Cohen's Kappa** | -0.0054 | TBD | - |

*(ENR metrics pendientes de cálculo)*

---

## 🔧 Comandos Útiles

### Listar todos los artifacts

```bash
# Por enfoque
find artifacts/BSL/ -type f -name "*.json" -o -name "*.joblib" | sort
find artifacts/ENR/ -type f -name "*.json" -o -name "*.joblib" | sort

# Por categoría
find artifacts/ -type f -name "*_model_*" | sort
find artifacts/ -type f -name "*_metric_*" | sort
find artifacts/ -type f -name "*_config_*" | sort
```

### Tamaños de artifacts

```bash
du -sh artifacts/BSL/
du -sh artifacts/ENR/
du -sh artifacts/CMP/
```

### Validar integridad

```bash
# Verificar que todos los artifacts existan
make validate-artifacts  # (si existe en Makefile)
```

---

## 📚 Documentación Adicional

- **Nomenclatura completa:** `Documents/References/NOMENCLATURA_ARTIFACTS_PROPUESTA.md`
- **Arquitectura:** `Documents/Architecture/`
- **Notebooks:** `notebooks/INDEX.md`

---

## ⚠️ Notas Importantes

1. **Git LFS:** Artifacts grandes (`.joblib`, `.pt`) deben usar Git LFS
2. **Versionamiento:** Incrementar versión (`v01` → `v02`) cuando cambien hiperparámetros
3. **Backup:** Artifacts están en `.gitignore` excepto configs pequeños
4. **Reproducibilidad:** Usar `random_state=42` en todos los experimentos

---

## 🔐 Control de Versiones

### BSL Artifacts

| Versión | Fecha | Cambios | Notebook |
|---------|-------|---------|----------|
| **v01** | 2025-11-10 | Primera versión baseline | `BSL_ML_gld_tfidf_lr_01.ipynb` |

### ENR Artifacts

| Versión | Fecha | Cambios | Notebook |
|---------|-------|---------|----------|
| **v01** | TBD | Primera versión enriquecida | `ENR_ML_gld_tfidf_lr_01.ipynb` |

---

**Mantenido por:** Felipe Rosero (felipe.rosero@epn.edu.ec)
**Última revisión:** 10 de Noviembre, 2025
