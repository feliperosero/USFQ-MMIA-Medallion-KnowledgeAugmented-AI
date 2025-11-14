# Resultados: Mistral-7B Enriched (ENR_DL_gld_mistral_03)

**Fecha:** 14 de Noviembre, 2025  
**Notebook:** `ENR_DL_gld_mistral_03.ipynb`  
**Modelo:** Mistral-7B-Instruct-v0.2 con LoRA + Features Ontológicas  
**Dataset:** gold_enriched_ontology.parquet (968/323/323 train/val/test)

---

## 📊 Resultados Finales (Test Set)

| Métrica | Valor |
|---------|-------|
| **Accuracy** | 55.73% |
| **F1-Macro** | **0.4833** |
| **F1-Weighted** | 0.5477 |
| **Precision-Macro** | 0.5748 |
| **Recall-Macro** | 0.4792 |

### Métricas por Clase

| Clase | Precision | Recall | F1-Score | Support |
|-------|-----------|--------|----------|---------|
| **Negativo** | 0.60 | 0.18 | 0.2812 | 49 |
| **Neutro** | 0.44 | 0.64 | 0.5236 | 112 |
| **Positivo** | 0.68 | 0.61 | **0.6450** | 162 |

### Confusion Matrix

```
         Pred Neg  Pred Neu  Pred Pos
True Neg    [  9      31        9 ]
True Neu    [  3      72       37 ]
True Pos    [  3      60       99 ]
```

**Análisis de Confusion Matrix:**
- Negativo: Alta confusión con Neutro (31/49 = 63.3%)
- Neutro: Mejor recall que BSL (72/112 = 64.3%)
- Positivo: Recall moderado (99/162 = 61.1%)

---

## 🆚 Comparación BSL vs ENR

### Métricas Generales

| Métrica | BSL | ENR | Diferencia | Cambio % |
|---------|-----|-----|------------|----------|
| **F1-Macro** | 0.4740 | **0.4833** | **+0.0093** | **+1.96%** ✅ |
| Accuracy | 58.20% | 55.73% | -2.47% | -4.24% ⚠️ |
| F1-Weighted | 0.5551 | 0.5477 | -0.0074 | -1.33% |
| Precision-Macro | 0.6049 | 0.5748 | -0.0301 | -4.98% |
| Recall-Macro | 0.4706 | 0.4792 | +0.0086 | +1.83% |

**Conclusión:** ENR tiene **ligeramente mejor F1-Macro** (+1.96%) pero **peor Accuracy** (-4.24%).

### Comparación por Clase

| Clase | Métrica | BSL | ENR | Diferencia |
|-------|---------|-----|-----|------------|
| **Negativo** | F1 | 0.2373 | **0.2812** | **+18.5%** ✅ |
| | Precision | 0.70 | 0.60 | -14.3% |
| | Recall | 0.14 | 0.18 | +28.6% |
| **Neutro** | F1 | 0.4846 | **0.5236** | **+8.0%** ✅ |
| | Precision | 0.48 | 0.44 | -8.3% |
| | Recall | 0.49 | 0.64 | +30.6% |
| **Positivo** | F1 | **0.7000** | 0.6450 | **-7.9%** ⚠️ |
| | Precision | 0.64 | 0.68 | +6.3% |
| | Recall | 0.78 | 0.61 | -21.8% |

**Hallazgos:**
- ✅ **Negativo:** ENR mejora F1 en +18.5% (mejor recall)
- ✅ **Neutro:** ENR mejora F1 en +8.0% (mejor recall +30.6%)
- ❌ **Positivo:** ENR empeora F1 en -7.9% (peor recall -21.8%)

**Trade-off:** Las features ontológicas ayudan a detectar mejor las clases minoritarias (Negativo, Neutro) a costa de peor performance en Positivo.

---

## 🏗️ Diferencias con BSL

### Features Ontológicas en Prompt

ENR incluye 6 features ontológicas adicionales en el prompt template:

```python
PROMPT_TEMPLATE_ENR = """[INST] Analiza el sentimiento del siguiente post de Reddit sobre Inteligencia Artificial.

Contexto adicional (conceptos detectados en ontología):
- IA Positivo: {ont_ia_pos} | IA Negativo: {ont_ia_neg}
- ML Positivo: {ont_ml_pos} | Tecnología Positivo: {ont_tec_pos}
- Futuro Positivo: {ont_fut_pos} | Datos Positivo: {ont_dat_pos}

Post:
{text}

Clasifica el sentimiento como NEGATIVO, NEUTRO, o POSITIVO.

Sentimiento: [/INST] {label}"""
```

**Features utilizadas:**
1. `ont_InteligenciaArtificial_Positivo`
2. `ont_InteligenciaArtificial_Negativo`
3. `ont_AprendizajeAutomatico_Positivo`
4. `ont_Tecnologia_Positivo`
5. `ont_Futuro_Positivo`
6. `ont_Datos_Positivo`

**Ejemplo de valores:**
- La mayoría de posts tienen valores 0 (concepto no detectado)
- Prompts típicamente tienen 0-2 conceptos detectados
- Promedio de caracteres: 752 (vs 600 en BSL)

### Arquitectura y Training

**Idéntico a BSL:**
- Mismo modelo base (Mistral-7B-Instruct-v0.2)
- Misma configuración LoRA (r=16, alpha=32)
- Mismos hyperparámetros de training
- Mismo loss masking corregido

**Única diferencia:** Prompt template con features ontológicas

---

## ⏱️ Tiempos de Ejecución

| Etapa | BSL | ENR | Diferencia |
|-------|-----|-----|------------|
| Carga del modelo | ~2 min | ~2 min | - |
| Training (3 epochs) | 6.2 min | **7.8 min** | +25.8% |
| Evaluación (test) | 2.2 min | 3.3 min | +50% |
| **Total** | 10.4 min | **13.1 min** | **+26%** |

**Observación:** ENR es ~26% más lento debido a prompts más largos.

### Training Loss Evolution

```
Epoch 1: train_loss=0.2538, val_loss=0.2509
Epoch 2: train_loss=0.1362, val_loss=0.2856
Epoch 3: train_loss=0.0336, val_loss=0.5014
Final:   train_loss=0.1389
```

**⚠️ Problema:** Severo overfitting en epoch 3 (val_loss salta de 0.2856 a 0.5014)

---

## 📈 Comparación con Otros Modelos (ENR)

### vs. CNN1D Enriched

| Métrica | CNN1D ENR | Mistral ENR | Diferencia |
|---------|-----------|-------------|------------|
| **F1-Macro** | **0.5527** | 0.4833 | **-12.6%** ⚠️ |
| Accuracy | 62.85% | 55.73% | -11.3% |
| Training time | ~11 seg | ~7.8 min | **42x más lento** |
| Mejora vs BSL | +0.27% | +1.96% | **7x más impacto** ✅ |

**Conclusión:** Aunque Mistral ENR sigue siendo peor que CNN ENR en términos absolutos, las features ontológicas tienen **mayor impacto relativo** en Mistral (+1.96%) que en CNN (+0.27%).

### Comparación de Mejoras ENR vs BSL

| Modelo | F1 BSL | F1 ENR | Mejora Absoluta | Mejora % |
|--------|--------|--------|-----------------|----------|
| **CNN1D** | 0.5512 | 0.5527 | +0.0015 | +0.27% |
| **Mistral** | 0.4740 | 0.4833 | +0.0093 | **+1.96%** |

**Hallazgo clave:** Las features ontológicas tienen **7.3x mayor impacto relativo** en Mistral que en CNN.

---

## 💡 Hallazgos Clave

### ✅ Fortalezas de ENR vs BSL

1. **Mejor F1-Macro:** +1.96% (0.4740 → 0.4833)
2. **Mejor recall en clases minoritarias:**
   - Negativo: +28.6% recall (0.14 → 0.18)
   - Neutro: +30.6% recall (0.49 → 0.64)
3. **Mejor balance entre clases:** Menos sesgado hacia Positivo
4. **Mayor impacto que en CNN:** Features ontológicas aportan más a LLMs

### ❌ Debilidades de ENR vs BSL

1. **Peor Accuracy:** -4.24% (58.20% → 55.73%)
2. **Peor en clase mayoritaria:**
   - Positivo: -7.9% F1, -21.8% recall
3. **Más overfitting:** Val loss explota en epoch 3 (0.5014)
4. **Más lento:** +26% tiempo de training
5. **Aún peor que CNN:** F1=0.4833 vs 0.5527 (-12.6%)

### 🔍 Análisis del Impacto de Features Ontológicas

**¿Por qué tienen más impacto en Mistral que en CNN?**

1. **Prompt engineering:** Mistral puede "entender" el contexto semántico de las features
2. **Representación explícita:** Las features se presentan como contexto legible
3. **Instrucción clara:** El prompt dice "conceptos detectados" → modelo los usa como hints
4. **CNN solo ve números:** Para CNN, las 6 features son solo 6 dimensiones más en el input

**Ejemplo de prompt con features:**
```
Contexto adicional (conceptos detectados en ontología):
- IA Positivo: 2 | IA Negativo: 0
- ML Positivo: 1 | Tecnología Positivo: 1
- Futuro Positivo: 0 | Datos Positivo: 0

Post: "AI will revolutionize healthcare..."
```

Mistral puede razonar: "El post menciona IA positivo 2 veces, ML positivo 1 vez → probablemente sentimiento positivo"

---

## 🎯 Recomendaciones

### Para Mejorar ENR

1. **Reducir overfitting:**
   ```python
   # Detener en epoch 2 (val_loss mínimo)
   early_stopping_patience = 1
   # O reducir learning rate
   learning_rate = 1e-4  # en vez de 2e-4
   ```

2. **Mejorar prompt engineering:**
   - Agregar explicación de qué significan los conceptos
   - Incluir ejemplos (few-shot)
   - Normalizar features (actualmente valores absolutos)

3. **Features adicionales:**
   - Incluir features emocionales negativas (miedo, enojo)
   - Agregar densidad de dominio
   - Polaridad emocional agregada

4. **Balanceo de clases:**
   - Usar class weights para compensar desbalance
   - Oversampling de Negativo y Neutro

### Comparación de Estrategias

| Estrategia | F1-Macro Esperado | Complejidad | Costo |
|------------|-------------------|-------------|-------|
| **Detener en Epoch 2** | ~0.49 | Baja | Gratis |
| **Class weights** | ~0.50 | Media | Gratis |
| **Few-shot prompting** | ~0.51 | Alta | Gratis |
| **Más datos (silver)** | ~0.52-0.55 | Media | Medio |

---

## 📊 Análisis de Confusión: ¿Por qué ENR clasifica diferente?

### Cambios en Predicciones (BSL → ENR)

**Predicciones que cambiaron:**
- ~40 posts clasificados diferente entre BSL y ENR

**Patrones observados:**

1. **Negativo → Neutro (BSL) vs Negativo correcto (ENR):**
   - Posts con `ont_ia_neg > 0` mejor detectados en ENR
   - Features ontológicas ayudan a identificar negatividad implícita

2. **Positivo → Neutro (ENR) vs Positivo correcto (BSL):**
   - Posts con muchos conceptos positivos pero tono neutral
   - ENR es más conservador con features contradictorias

3. **Neutro mejor clasificado (ENR):**
   - Posts con features balanceadas (pos y neg)
   - ENR reconoce neutralidad cuando hay conceptos mixtos

---

## 🔬 Conclusiones del Experimento

### Pregunta de Investigación
**¿Mejoran las features ontológicas el rendimiento de Mistral-7B en clasificación de sentimiento?**

**Respuesta:** **SÍ, marginalmente** (+1.96% F1-Macro)

### Trade-offs Identificados

| Aspecto | Ganancia | Pérdida |
|---------|----------|---------|
| **F1-Macro** | +1.96% ✅ | - |
| **Clases minoritarias** | Negativo +18.5%, Neutro +8.0% ✅ | - |
| **Clase mayoritaria** | - | Positivo -7.9% ❌ |
| **Accuracy** | - | -4.24% ❌ |
| **Tiempo** | - | +26% más lento ❌ |
| **Overfitting** | - | Val loss peor ❌ |

### Recomendación Final

**Para producción:** **NO USAR** Mistral ENR porque:
- ❌ F1=0.4833 sigue siendo peor que CNN ENR (0.5527)
- ❌ 42x más lento que CNN
- ❌ Mayor overfitting
- ❌ Mayor consumo de recursos

**Para investigación:** **INTERESANTE** explorar porque:
- ✅ Las features ontológicas tienen mayor impacto en LLMs que en CNNs
- ✅ Demuestra que prompt engineering con features estructuradas funciona
- ✅ Mejor balance entre clases (menos sesgo hacia mayoritaria)

**Próximos pasos sugeridos:**
1. Probar con dataset más grande (silver + gold)
2. Experimentar con otros LLMs (Llama-3, Gemma)
3. Few-shot prompting con features ontológicas
4. Ensemble: CNN para clasificación base + Mistral para casos difíciles

---

## 📁 Artifacts Generados

```
artifacts/ENR/
├── models/
│   └── ENR_model_gld_mistral_03/
│       ├── adapter_config.json
│       ├── adapter_model.safetensors
│       └── tokenizer files
└── metrics/
    └── ENR_metric_gld_mistral_03.json

outputs/metrics_enr_mistral/
├── confusion_matrix.png
├── per_class_metrics.png
└── training_curves.png
```

---

## 📚 Referencias

- **BSL Results:** [RESULTADOS_MISTRAL_BSL.md](./RESULTADOS_MISTRAL_BSL.md)
- **Ontology Features:** [ANALISIS_REPRODUCIBILIDAD_ONTOLOGIA.md](../../ANALISIS_REPRODUCIBILIDAD_ONTOLOGIA.md)
- **Notebook:** `notebooks/ENR_DL_gld_mistral_03.ipynb`
- **Dataset:** `data/gold/gold_enriched_ontology.parquet`

---

**Última actualización:** 14 de Noviembre, 2025
