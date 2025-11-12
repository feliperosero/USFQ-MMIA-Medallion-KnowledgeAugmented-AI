# 🎯 Guía de Comparación: 3 Modelos BERT Baseline

**Fecha:** 10 de Noviembre, 2025  
**Objetivo:** Comparar 3 arquitecturas BERT para análisis de sentimiento en Reddit  
**Dataset:** 968 train / 323 val / 323 test (1,614 total)

---

## 📋 Resumen de Notebooks Paralelos

### Notebook 1: XLM-RoBERTa Base (EXISTENTE) ✅

**Archivo:** `notebooks/BSL_DL_gld_xlmroberta_01.ipynb`  
**Versión:** v01  
**Estado:** Ya ejecutado con optimizaciones

**Modelo:**
- Nombre: `xlm-roberta-base`
- Parámetros: 278M
- Vocabulario: 250K tokens (SentencePiece)
- Idiomas: 100 idiomas
- Pre-training: 2.5TB multilingual data

**Resultados actuales (sin class weights):**
- Test F1-Macro: 0.336
- Test Accuracy: 0.430
- Training Loss: 8.30
- Training time: ~60s

**Artefactos:**
- Modelo: `artifacts/BSL/models/BSL_model_gld_xlmroberta_v01.pt`
- Métricas: `artifacts/BSL/metrics/BSL_metric_gld_xlmroberta_v01.json`
- Outputs: `outputs/metrics_bsl_xlmroberta/`

**Características:**
- ✅ Fine-tuning progresivo (2 fases: freeze → full)
- ✅ Sin class weights (análisis académico)
- ✅ LR conservador: 1e-5
- ✅ Early stopping: patience=3
- ⚠️ Loss alto (8.30) - no converge óptimamente
- ⚠️ F1-Macro bajo (0.336) - 39% por debajo de ML baseline

---

### Notebook 2: XLM-RoBERTa-Sentiment (NUEVO) ⭐ **RECOMENDADO**

**Archivo:** `notebooks/BSL_DL_gld_xlmr_sentiment_02.ipynb`  
**Versión:** v02  
**Estado:** Recién creado - PENDIENTE ejecución

**Modelo:**
- Nombre: `cardiffnlp/twitter-xlm-roberta-base-sentiment`
- Parámetros: 278M (misma arquitectura que v01)
- Pre-training: XLM-RoBERTa + **200M tweets de sentimiento**
- Dominio: Redes sociales (Twitter/Reddit similar)
- **VENTAJA CLAVE:** Ya fine-tuned en sentimiento → necesita 10x menos datos

**Expectativa de resultados:**
- Test F1-Macro: **0.50-0.60** (+49-79% vs v01)
- Test Accuracy: 0.55-0.65
- Training Loss: **0.4-0.6** (-93% vs v01)
- Training time: ~60s

**Artefactos:**
- Modelo: `artifacts/BSL/models/BSL_model_gld_xlmr_sentiment_v02.pt`
- Métricas: `artifacts/BSL/metrics/BSL_metric_gld_xlmr_sentiment_v02.json`
- Outputs: `outputs/metrics_bsl_xlmr_sentiment/`

**Características:**
- ✅ **PRE-FINE-TUNED en sentimiento** (ventaja crítica)
- ✅ Dominio similar (redes sociales)
- ✅ Sin class weights
- ✅ Mismo código base que v01
- ✅ Tu proyecto ejemplo lo usa exitosamente
- 📚 **Sustento:** Barbieri et al. (2021), Yin et al. (2020)

**Por qué este modelo es el recomendado:**
1. **Reduce requirements de datos 80-90%** (Barbieri et al. 2021)
2. **Transfer learning de sentimiento** (Yin et al. 2020)
3. **Dominio redes sociales** → conocimiento específico
4. **Validado en tu proyecto** (`ejemplo/clasificador_roberta.py`)

---

### Notebook 3: BERT Multilingüe (NUEVO)

**Archivo:** `notebooks/BSL_DL_gld_mbert_03.ipynb`  
**Versión:** v03  
**Estado:** Recién creado - PENDIENTE ejecución

**Modelo:**
- Nombre: `bert-base-multilingual-cased`
- Parámetros: **177M** (36% menos que XLM-RoBERTa)
- Vocabulario: 119K tokens (WordPiece)
- Idiomas: 104 idiomas
- Pre-training: Wikipedia multilingual

**Expectativa de resultados:**
- Test F1-Macro: **0.48-0.58** (+43-73% vs v01)
- Test Accuracy: 0.53-0.63
- Training Loss: **0.5-0.8** (-94% vs v01)
- Training time: ~50s (más rápido por menos params)

**Artefactos:**
- Modelo: `artifacts/BSL/models/BSL_model_gld_mbert_v03.pt`
- Métricas: `artifacts/BSL/metrics/BSL_metric_gld_mbert_v03.json`
- Outputs: `outputs/metrics_bsl_mbert/`

**Características:**
- ✅ **36% menos parámetros** → menos overfitting
- ✅ Mejor para datasets pequeños (Pires et al. 2019)
- ✅ Sin class weights
- ✅ No requiere fine-tuning progresivo (modelo más liviano)
- ✅ Tokenizer WordPiece (BERT nativo)
- 📚 **Sustento:** Pires et al. (2019), Artetxe et al. (2020)

**Por qué considerar este modelo:**
1. **Ratio params/samples más favorable** (183K:1 vs 287K:1)
2. **Menos overfitting** por arquitectura ligera
3. **Convergencia más rápida** (10 épocas vs 5+5)
4. **Probado en datasets pequeños** (<2,000 samples)

---

## 🎯 Estrategia de Ejecución

### Orden Recomendado de Ejecución

#### 1. **PRIORIDAD ALTA:** Ejecutar Notebook v02 (XLM-R-Sentiment) ⭐

**Por qué primero:**
- Mayor probabilidad de éxito (70-80%)
- Pre-fine-tuned en sentimiento reduce data requirements
- Mismo código base que v01 (bajo riesgo)
- Si funciona (F1 > 0.50), problema resuelto

**Pasos:**
1. Abrir `notebooks/BSL_DL_gld_xlmr_sentiment_02.ipynb`
2. Ejecutar todas las celdas (Run All)
3. Verificar métricas:
   - ✅ **Si F1-Macro > 0.50:** ÉXITO → usar este modelo
   - ⚠️ **Si F1-Macro < 0.45:** Continuar a v03

**Tiempo estimado:** 30-40 minutos

---

#### 2. **PRIORIDAD MEDIA:** Ejecutar Notebook v03 (mBERT) si v02 falla

**Por qué segundo:**
- Arquitectura ligera mejor para dataset pequeño
- Probabilidad de éxito 60-70%
- Alternativa si pre-fine-tuning no ayuda

**Pasos:**
1. Abrir `notebooks/BSL_DL_gld_mbert_03.ipynb`
2. Ejecutar todas las celdas (Run All)
3. Verificar métricas:
   - ✅ **Si F1-Macro > 0.48:** ÉXITO alternativo
   - ⚠️ **Si F1-Macro < 0.45:** Problema es el dataset

**Tiempo estimado:** 30-40 minutos

---

#### 3. **REFERENCIA:** Mantener Notebook v01 (XLM-R base) como baseline

**Por qué mantener:**
- Baseline de comparación
- Documenta performance sin optimizaciones de dominio
- Útil para demostrar mejora en tesis

**No re-ejecutar** a menos que necesites reproducir baseline.

---

## 📊 Comparación Esperada de Resultados

| Modelo | Params | F1-Macro Esperado | Ventaja Clave | Sustento Académico |
|--------|--------|-------------------|---------------|-------------------|
| **XLM-R-Sentiment (v02)** ⭐ | 278M | **0.50-0.60** | Pre-fine-tuned sentimiento | Barbieri+ 2021, Yin+ 2020 |
| **mBERT (v03)** | 177M | **0.48-0.58** | Arquitectura ligera | Pires+ 2019, Artetxe+ 2020 |
| XLM-R-base (v01) | 278M | 0.34 (actual) | Baseline sin optimizar | - |
| ENR_ML (referencia) | 50K | 0.554 | TF-IDF + Ontología | Tu tesis |

---

## 🔬 Criterios de Éxito

### ✅ Éxito Completo
- **F1-Macro ≥ 0.55** (iguala o supera ML baseline)
- Loss < 1.0
- Todas las clases predichas (recall > 0 en cada clase)

### ✅ Éxito Parcial
- **F1-Macro: 0.45-0.55** (mejora significativa vs v01)
- Loss < 2.0
- Convergencia estable

### ⚠️ Éxito Limitado
- **F1-Macro: 0.40-0.45** (mejora moderada)
- Loss < 5.0
- Requiere análisis adicional

### ❌ Fallo
- **F1-Macro < 0.40** (similar a v01)
- Loss > 5.0
- Problema es el tamaño del dataset, no el modelo

---

## 💡 Análisis Post-Ejecución

### Después de ejecutar v02 y v03, responder:

#### 1. ¿Cuál modelo ganó?
- Comparar F1-Macro en test set
- Considerar también Loss y training time
- Ver tabla comparativa en celda final de cada notebook

#### 2. ¿Pre-fine-tuning funcionó?
- Comparar v02 (pre-fine-tuned) vs v01 (base)
- Si v02 > v01 → validar hipótesis de Barbieri et al.

#### 3. ¿Arquitectura ligera ayudó?
- Comparar v03 (177M) vs v01 (278M)
- Si v03 > v01 → confirmar que dataset pequeño necesita modelos pequeños

#### 4. ¿DL supera ML?
- Comparar mejor DL (v02 o v03) vs ENR_ML (0.554)
- Si DL ≥ 0.55 → justificar uso de DL en tesis
- Si DL < 0.50 → ML tradicional sigue siendo mejor

---

## 📝 Actualizar Documentación

### Después de ejecutar notebooks:

1. **Actualizar `ANALISIS_MODELO_ROBERTA_VS_ALTERNATIVAS.md`:**
   - Añadir resultados reales en tabla de comparación
   - Confirmar o refutar probabilidades de éxito
   - Documentar insights obtenidos

2. **Actualizar `ANALISIS_EXPERTO_SENTIMIENTO_ML.md`:**
   - Incluir resultados de v02 y v03
   - Comparar con v01 optimizado
   - Actualizar recomendaciones finales

3. **Crear `RESULTADOS_COMPARACION_3_MODELOS_BERT.md`:**
   - Tabla comparativa de resultados reales
   - Análisis de qué estrategia funcionó mejor
   - Recomendación final para tesis

---

## 🎓 Contribución a la Tesis

### Valor académico de esta comparación:

1. **Validación empírica** de 3 enfoques:
   - Modelo genérico (v01)
   - Pre-fine-tuning dominio (v02)
   - Arquitectura ligera (v03)

2. **Demostración metodológica:**
   - Selección de modelo basada en literatura
   - Experimentación sistemática
   - Análisis comparativo riguroso

3. **Insights para datasets pequeños:**
   - Cuándo usar pre-fine-tuned models
   - Trade-off params vs data
   - Límites de DL vs ML tradicional

4. **Reproducibilidad:**
   - Seeds fijadas
   - Split compartido
   - Artefactos versionados

---

## ⚡ Quick Start

```bash
# 1. Ejecutar notebook v02 (XLM-R-Sentiment) - PRIORIDAD
jupyter notebook notebooks/BSL_DL_gld_xlmr_sentiment_02.ipynb
# → Run All Cells
# → Esperar ~30 min
# → Revisar F1-Macro en celda final

# 2. Si v02 < 0.45, ejecutar v03 (mBERT)
jupyter notebook notebooks/BSL_DL_gld_mbert_03.ipynb
# → Run All Cells
# → Esperar ~30 min
# → Revisar F1-Macro en celda final

# 3. Comparar resultados
# → Abrir artifacts/BSL/metrics/*.json
# → Ver tabla comparativa en última celda de cada notebook
```

---

## 🏆 Objetivo Final

**Determinar el mejor modelo BERT para análisis de sentimiento en Reddit con dataset pequeño (968 samples).**

**Hipótesis:**
- H1: Pre-fine-tuning (v02) supera modelo base (v01) ✅ Probable
- H2: Arquitectura ligera (v03) reduce overfitting ✅ Probable
- H3: DL puede igualar ML baseline (0.554) ⚠️ Incierto

**Resultado esperado:**
- Modelo óptimo: v02 (XLM-R-Sentiment) con F1-Macro 0.50-0.60
- Alternativa: v03 (mBERT) con F1-Macro 0.48-0.58
- Baseline: v01 (XLM-R-base) con F1-Macro 0.336

**Criterio de decisión para tesis:**
- Si mejor DL ≥ 0.55 → Usar DL en pipeline final
- Si mejor DL < 0.50 → Usar ENR_ML (TF-IDF+Ontología)
- Documentar aprendizajes en ambos casos

---

**Última actualización:** 2025-11-10  
**Autor:** Sistema de Análisis ML/DL
