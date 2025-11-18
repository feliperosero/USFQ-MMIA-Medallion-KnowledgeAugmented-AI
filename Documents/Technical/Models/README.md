# Documentación de Modelos - Análisis de Sentimiento

**Categoría:** Technical / Models  
**Última actualización:** 2025-11-12

---

## 📋 Contenido

Esta carpeta contiene análisis, experimentos y documentación de modelos de Machine Learning y Deep Learning para clasificación de sentimiento en el dataset Gold.

---

## 🤖 Modelos Deep Learning

### SetFit (Sentence Transformers + Fine-tuning)

**Estado:** ✅ Modelo optimizado y validado  
**F1-Macro:** 0.5497 (+4.71% vs original, 99.23% del baseline ML)

| Documento | Descripción |
|-----------|-------------|
| [`RESUMEN_setfit_v04.md`](RESUMEN_setfit_v04.md) | Resumen ejecutivo con resultados clave y configuración óptima |
| [`README_BSL_DL_gld_setfit_04.md`](README_BSL_DL_gld_setfit_04.md) | Documentación completa del modelo SetFit v04 |
| [`ANALISIS_OPTIMIZACION_SETFIT.md`](ANALISIS_OPTIMIZACION_SETFIT.md) | Análisis detallado del proceso de optimización |

**Hallazgos clave:**
- ✅ Optimización manual superior a Optuna (20 trials)
- ✅ Few-shot learning efectivo (968 samples)
- ⚠️ Clase negativa requiere mejoras (F1=0.35)

---

### BERT Multilingües (XLM-R, mBERT, XLM-R-Sentiment)

**Estado:** ✅ Comparación completa - XLM-R-Sentiment ganador  
**F1-Macro:** ~0.37 (mejor modelo: XLM-R-Sentiment sin class weights)

| Documento | Descripción |
|-----------|-------------|
| [`INFORME_FINAL_COMPARACION_MODELOS_BERT.md`](INFORME_FINAL_COMPARACION_MODELOS_BERT.md) | Informe final comparativo de 3 modelos BERT |
| [`GUIA_COMPARACION_3_MODELOS_BERT.md`](GUIA_COMPARACION_3_MODELOS_BERT.md) | Guía metodológica para replicar comparación |
| [`ANALISIS_MODELO_ROBERTA_VS_ALTERNATIVAS.md`](ANALISIS_MODELO_ROBERTA_VS_ALTERNATIVAS.md) | Análisis crítico XLM-RoBERTa vs alternativas |

**Hallazgos clave:**
- ✅ Pre-fine-tuning > tamaño de modelo
- ⚠️ Class weights contraproducentes en datasets pequeños
- 📊 XLM-R-Sentiment: F1=0.37, mejor trade-off

---

## 📊 Análisis y Optimización

### Optimización ML/DL

| Documento | Descripción |
|-----------|-------------|
| [`ANALISIS_EXPERTO_SENTIMIENTO_ML.md`](ANALISIS_EXPERTO_SENTIMIENTO_ML.md) | Análisis experto de optimización ML/DL |
| [`PLAN_MEJORA_BSL_DL_ACADEMICO.md`](PLAN_MEJORA_BSL_DL_ACADEMICO.md) | Plan de mejora con fundamentación académica |

**Hallazgos clave:**
- ⚠️ Class weights (`sqrt`) contraproducentes para transformers en datasets pequeños
- ✅ Regularización L2 efectiva
- ✅ Learning rate adaptativo (warmup + decay)

---

## 🎯 Comparativa de Modelos

### Ranking por Performance (F1-Macro)

| Modelo | F1-Macro | Estado | Documento |
|--------|----------|--------|-----------|
| **ML Baseline (TF-IDF + LR)** | **0.5540** | ✅ Referencia | - |
| **SetFit Optimizado** | **0.5497** | ✅ Producción | [RESUMEN_setfit_v04.md](RESUMEN_setfit_v04.md) |
| **XLM-R-Sentiment** | **0.37** | ⚠️ Underperforming | [INFORME_FINAL_COMPARACION_MODELOS_BERT.md](INFORME_FINAL_COMPARACION_MODELOS_BERT.md) |
| **XLM-RoBERTa Base** | **0.33** | ⚠️ Underperforming | [ANALISIS_MODELO_ROBERTA_VS_ALTERNATIVAS.md](ANALISIS_MODELO_ROBERTA_VS_ALTERNATIVAS.md) |
| **mBERT** | **0.28** | ❌ Descartado | [INFORME_FINAL_COMPARACION_MODELOS_BERT.md](INFORME_FINAL_COMPARACION_MODELOS_BERT.md) |

### Conclusión General

**SetFit optimizado es la mejor alternativa DL**, alcanzando el **99.23% del rendimiento ML** con ventajas adicionales:
- ✅ Embeddings semánticos reutilizables
- ✅ Transferibilidad a otros idiomas/dominios
- ✅ Inferencia rápida (~2-3ms por texto)

**Transformers BERT** underperforman significativamente (~33-37% F1) por:
- ❌ Dataset pequeño (1,614 posts)
- ❌ Falta de fine-tuning en dominio específico (IA/Reddit)
- ❌ Class imbalance no resuelto efectivamente

---

## 🔗 Referencias Cruzadas

### Relacionado con Ontología
- [`Documents/Ontology/`](../../Ontology/) - Mejoras v04 que potenciaron baseline ML
- [`Documents/Operations/USO_DATASET_ENRIQUECIDO.md`](../../Operations/USO_DATASET_ENRIQUECIDO.md) - Guía de uso del dataset

### Notebooks Asociados
- `notebooks/BSL_DL_gld_setfit_04.ipynb` - SetFit implementación
- `notebooks/BSL_DL_gld_xlmroberta_01.ipynb` - XLM-RoBERTa baseline
- `notebooks/BSL_DL_gld_mbert_03.ipynb` - mBERT comparación
- `notebooks/BSL_DL_gld_xlmr_sentiment_02.ipynb` - XLM-R-Sentiment

---

## 📅 Cronología

- **2025-11-10**: Experimentos BERT multilingües (3 modelos)
- **2025-11-10**: Optimización SetFit v04
- **2025-11-11**: Mejoras ontología v04 (+10.82% ML baseline)
- **2025-11-12**: Reorganización documentación

---

**Mantenedor:** Felipe Rosero  
**Contacto:** [Tu contacto aquí]
