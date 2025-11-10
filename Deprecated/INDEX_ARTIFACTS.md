# 📦 Índice de Artifacts Archivados

**Fecha de depuración:** 3 de Noviembre, 2025
**Ejecutado por:** Depuración sistemática basada en análisis MD5 y uso en código

---

## 📂 Estructura Creada

```
Deprecated/Artifacts_Legacy/
├── Tests/                     # Archivos de testing temporal
├── Modelos_Baseline/          # Modelos baseline redundantes
└── Metricas_Redundantes/      # Métricas con info en JSON
```

---

## 🗂️ Archivos Archivados

### 1. Tests Temporales → `Tests/`

| Archivo Original | Tamaño | Razón de Archivo |
|-----------------|--------|------------------|
| `smoke_test_results.json` | 1.2 KB | Resultados de smoke test temporal - no crítico para producción |
| `samples_inferencia_shacl.json` | 6.2 KB | Samples de inferencia SHACL - reproducible desde código |
| `samples_inferencia_shacl.csv` | 3.3 KB | Versión CSV del anterior - duplicado de información |

**Total archivado:** 10.7 KB

**Justificación:**
- Son resultados de pruebas temporales, no métricas finales del modelo
- Se pueden regenerar ejecutando los notebooks correspondientes
- No se referencian en documentación final (`models-comparison.md`, etc.)

---

### 2. Modelos Baseline → `Modelos_Baseline/`

| Archivo Original | Tamaño | Razón de Archivo |
|-----------------|--------|------------------|
| `logistic_regression_baseline.joblib` | 78 KB | Modelo baseline con `class_weight` manual - supersedido |
| `logreg_tfidf_baseline.joblib` | 78 KB | Modelo baseline con `class_weight='balanced'` - supersedido |
| `baseline_metrics.joblib` | 347 B | Métricas de modelo baseline - info obsoleta |

**Total archivado:** 156.3 KB

**Justificación - Análisis Detallado:**

#### Comparación de Modelos:
```python
# logistic_regression_baseline.joblib
class_weight: {0: 0.745, 1: 2.144, 2: 0.109}  # Pesos manuales

# logreg_tfidf_baseline.joblib
class_weight: 'balanced'                       # Pesos automáticos
```

**Diferencias encontradas:**
- ❌ **NO son duplicados exactos** (MD5 diferente: `377e81...` vs `4122be...`)
- ⚠️ **Diferentes estrategias de balanceo de clases**
- 🔬 **Diferencia máxima en coeficientes:** 2.41 (significativa)

**¿Por qué archivarlos?**
1. **Documentación usa `metrics_baseline.json`:** El archivo JSON en `artifacts/` contiene las métricas finales documentadas
2. **Modelos supersedidos:** El proyecto evolucionó a modelos enriquecidos ontológicos
3. **Espacio:** 156 KB recuperados
4. **Preservación:** Archivados en `Deprecated/` para auditoría futura

**⚠️ IMPORTANTE:**
- `metrics_baseline.json` **SE MANTIENE** en `artifacts/` (es el baseline oficial documentado)
- Si necesitas los modelos baseline entrenados, están en `Deprecated/Artifacts_Legacy/Modelos_Baseline/`

---

### 3. Métricas Redundantes → `Metricas_Redundantes/`

| Archivo Original | Tamaño | Razón de Archivo |
|-----------------|--------|------------------|
| `metrics_enriched.joblib` | 96 B | Métricas básicas - `metrics_enriched.json` tiene MÁS información |

**Total archivado:** 96 B

**Justificación - Análisis de Contenido:**

#### metrics_enriched.joblib (ARCHIVADO):
```json
{
  "accuracy": 0.6985,
  "f1_binary": 0.758703481392557,
  "f1_macro": 0.6784856514224611,
  "roc_auc": 0.7657945843627469
}
```

#### metrics_enriched.json (MANTENIDO en artifacts/):
```json
{
  "model_name": "TF-IDF + Ontological Logistic Regression",
  "validation": {
    "accuracy": 0.7818181818181819,
    "f1_macro": 0.4867149758454106,
    "f1_weighted": 0.7435660957400088
  },
  "test": {
    "accuracy": 0.7831325301204819,
    "f1_macro": 0.48145483613109513,
    "f1_weighted": 0.7458553639016497
  },
  "dataset_info": {
    "train_size": 771,
    "val_size": 165,
    "test_size": 166,
    ...
  },
  "model_params": {...},
  "class_weights": {...},
  "feature_shapes": {...}
}
```

**Conclusión:**
- ✅ `metrics_enriched.json` contiene **información MÁS COMPLETA**
- ✅ Incluye métricas de validación + test + metadata del dataset
- ✅ Es el archivo usado en documentación (`models-comparison.md`)
- ❌ `.joblib` solo tiene 4 métricas básicas sin contexto

---

## 🗑️ Directorios Eliminados

| Directorio | Razón de Eliminación |
|-----------|---------------------|
| `artifacts/artifacts/` | Directorio duplicado vacío (error de creación) |
| `artifacts/checkpoints/` | Sin checkpoints DL - notebooks no generaron archivos |
| `artifacts/gold/baseline/` | Directorio vacío sin uso |
| `artifacts/gold/` | Quedó vacío después de eliminar `baseline/` |

**Total eliminado:** 4 directorios vacíos

---

## 📊 Resultado de la Depuración

### Antes
```
artifacts/
├── 40 archivos (6.1 MB)
├── 4 directorios (1 vacío, 3 subdirectorios vacíos)
└── ~7 archivos redundantes/obsoletos
```

### Después
```
artifacts/
├── 33 archivos (~5.94 MB)
├── 0 directorios vacíos
└── Solo archivos esenciales para pipeline

Deprecated/Artifacts_Legacy/
├── Tests/ (3 archivos, 10.7 KB)
├── Modelos_Baseline/ (3 archivos, 156.3 KB)
└── Metricas_Redundantes/ (1 archivo, 96 B)
```

**Totales:**
- ✅ **7 archivos archivados** (167.1 KB)
- ✅ **4 directorios eliminados** (0 KB)
- ✅ **33 archivos esenciales mantenidos** (~5.94 MB)

**Ahorro de espacio:** ~170 KB
**Reducción de clutter:** -7 archivos, -4 directorios

---

## ✅ Archivos Esenciales Mantenidos

### Modelos Productivos (5 archivos, ~2.7 MB)
```
✅ model_lr_enriched.joblib                    (60 KB)   - Modelo enriquecido final
✅ enriched_feature_extractor.joblib           (734 KB)  - Extractor 37 features ontológicas
✅ ontology_enricher.joblib                    (102 KB)  - Enriquecedor ontológico
✅ pipeline_enriched.joblib                    (799 KB)  - Pipeline completo enriquecido
✅ modelo_enriquecido_artifacts.joblib         (1.8 MB)  - Artefactos completos del modelo
```

### Vectorizadores (3 archivos, ~2.3 MB)
```
✅ tfidf_vectorizer_enriched.joblib            (619 KB)  - Vectorizador enriquecido
✅ tfidf_vectorizer_baseline.joblib            (819 KB)  - Vectorizador baseline
✅ tfidf_vectorizer.joblib                     (866 KB)  - Vectorizador genérico (investigar uso)
```

### Métricas Documentadas (8 archivos, ~12 KB)
```
✅ metrics_baseline.json                       (672 B)   - Métricas baseline oficiales
✅ metrics_enriched.json                       (1.1 KB)  - Métricas enriquecidas completas
✅ enriched_vs_baseline_comparison.json        (3.7 KB)  - Comparación A vs B ⭐
✅ scientific_diagnosis_enriched_vs_baseline.json (1.4 KB) - Diagnóstico científico
✅ scientific_improvements_results.json        (732 B)   - Resultados de mejoras
✅ ontology_coverage_summary.json              (439 B)   - Cobertura ontológica
✅ ontology_improvement_recommendations.json   (1.2 KB)  - Recomendaciones
✅ language_parity_report.json                 (287 B)   - Paridad ES/EN
```

### Configuraciones y Metadatos (11 archivos, ~27 KB)
```
✅ model_info_enriched.json                    (246 B)
✅ model_info.json                             (6.2 KB)
✅ gold_enriched_metadata.json                 (811 B)
✅ enriched_meta.joblib                        (700 B)
✅ features_en_uso.json                        (831 B)
✅ inference_defaults.json                     (1.0 KB)
✅ class_weights.json                          (210 B)   - Usado en notebook 04
✅ label_map.json                              (38 B)    - Usado en notebook 04
✅ metricas_basicas.json                       (182 B)
✅ resumen_completo.json                       (1.5 KB)
✅ lexico_prototipo.json                       (14 KB)   - Usado en notebook 01
```

### Splits y Features (6 archivos, ~99 KB)
```
✅ split_indices_enriched.joblib               (256 B)
✅ split_indices.joblib                        (78 KB)
✅ idx_test.npy                                (16 KB)
✅ top_features.joblib                         (911 B)   - Investigar uso
✅ lexico_prototipo.csv                        (3.9 KB)  - Usado en notebook 01
```

---

## 🔍 Archivos que Requieren Investigación Futura

### tfidf_vectorizer.joblib (866 KB)
**Estado:** Mantenido en `artifacts/`
**Razón:** No es duplicado de baseline ni enriched (MD5 diferentes)
**Acción pendiente:** Buscar uso en notebooks para determinar propósito
```bash
grep -r "tfidf_vectorizer.joblib" notebooks/ --include="*.ipynb"
```

### top_features.joblib (911 B)
**Estado:** Mantenido en `artifacts/`
**Razón:** Tamaño pequeño, potencialmente útil para análisis
**Acción pendiente:** Verificar uso en código
```bash
grep -r "top_features" notebooks/ src/
```

---

## 📝 Lecciones Aprendidas

1. ✅ **Análisis MD5 es crítico:** Archivos del mismo tamaño NO son necesariamente duplicados
2. ✅ **JSON > Joblib para métricas:** Más legible y completo en la mayoría de casos
3. ✅ **Verificar uso en código primero:** `lexico_prototipo` casi se archiva erróneamente
4. ⚠️ **Modelos pueden diferir en hiperparámetros:** Mismo algoritmo ≠ mismo modelo
5. 📦 **Archivar > Eliminar:** Deprecation permite recuperación futura si es necesario

---

## 🔗 Referencias

**Documentos generados:**
- `ESTRATEGIA_DEPURACION_ARTIFACTS.md` - Estrategia inicial
- `ARTIFACTS_ANALYSIS_REPORT.md` - Reporte de análisis detallado
- Este documento - Registro histórico de archivos movidos

**Archivos de métricas mantenidos en artifacts/:**
- `metrics_baseline.json` - Usado en `Documents/Technical/models-comparison.md`
- `metrics_enriched.json` - Usado en `Documents/Technical/models-comparison.md`
- `enriched_vs_baseline_comparison.json` - Comparación oficial

---

## 📄 Documentos Históricos Archivados (Nov 3, 2025)

### Archivos Movidos desde Root

| Archivo Original | Tamaño | Fecha | Ubicación Final | Razón |
|-----------------|--------|-------|----------------|-------|
| `VALIDACION_POST_REFACTORIZACION.md` | 5.5 KB | Oct 29 | `Deprecated/` | Validación histórica de refactorización |
| `TREE_COMPARISON.md` | 12 KB | Oct 30 | `Deprecated/` | Comparación de estructura de árbol histórica |

**Total archivado:** 17.5 KB

**Justificación:**
- Documentos históricos de procesos completados
- No relevantes para workflow actual
- Preservados para auditoría y referencia histórica
- Limpieza de root directory (solo README.md debe permanecer)

**Contexto:**
- `VALIDACION_POST_REFACTORIZACION.md`: Checklist de 25 archivos reorganizados el 29 de octubre
- `TREE_COMPARISON.md`: Comparación antes/después de refactorización del 30 de octubre

---

**Última actualización:** 3 de Noviembre, 2025
**Ejecutado en rama:** `develop`
**Validación post-depuración:** ✅ Completada
