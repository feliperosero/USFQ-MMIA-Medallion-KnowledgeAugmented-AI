# Evaluación del Modelo Enriquecido vs Baseline

**Fecha:** 2025-09-07 20:31:46  
**Notebook:** 02_gold_enriched_sentiment.ipynb  
**Modelo:** LogisticRegression con características enriquecidas ontológicamente  

## Resumen Ejecutivo

El modelo enriquecido incorpora características derivadas de la ontología de Reddit, incluyendo:
- Clasificación inferida de contenido
- Agregaciones de autor y subreddit
- Características temporales
- Normalizaciones contextuales
- Señales binarias ontológicas

## Métricas del Modelo Enriquecido

| Métrica | Valor |
|---------|-------|
| **Accuracy** | 0.6850 |
| **F1 Binary** | 0.0000 |
| **F1 Macro** | 0.4065 |
| **Precision** | 0.0000 |
| **Recall** | 0.0000 |
| **ROC-AUC** | 0.6246 |

## Características del Dataset

- **Total muestras entrenamiento:** 570,629
- **Total muestras prueba:** 142,658
- **Características totales:** 10,037
  - TF-IDF: 10,000
  - Numéricas: 19
  - Binarias: 18

## Validación Cruzada

- **CV Folds:** 5
- **CV Accuracy:** 0.6850 ± 0.0000
- **Rango CV:** [0.6850, 0.6850]



## Comparación con Baseline

❌ **Baseline no disponible para comparación**

El modelo baseline no fue encontrado en las rutas esperadas:
- `data/gold/gold_baseline_lr.parquet`
- `artifacts/baseline_metrics.json`
- `artifacts/metrics_baseline.json`

Para una evaluación completa, ejecute primero el notebook baseline y luego re-ejecute este análisis.



## Metadata Técnica

### Configuración del Modelo
- **Algoritmo:** LogisticRegression
- **Random State:** 42
- **Test Size:** 0.2
- **CV Folds:** 5

### TF-IDF Configuración
- **Max Features:** 10,000
- **Min DF:** 2
- **Max DF:** 0.95

### Archivos Procesados
- **Dataset Silver:** `../data/silver/silver.parquet`
- **Ontología:** `../src/ontology/ontology_protege/ontologia_reddit.ttl`
- **Output:** `../data/gold/gold_enriched.parquet`

### Distribución de Clases
- **Positivos (train):** 179,765 (31.5%)
- **Negativos (train):** 390,864 (68.5%)
- **Positivos (test):** 44,942 (31.5%)
- **Negativos (test):** 97,716 (68.5%)

---
*Reporte generado automáticamente por notebook*
