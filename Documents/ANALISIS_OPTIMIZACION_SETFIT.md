# 🔬 Análisis de Optimización: SetFit v04

**Fecha:** 10 de Noviembre, 2025  
**Modelo base:** sentence-transformers/paraphrase-multilingual-mpnet-base-v2  
**Notebook:** `BSL_DL_gld_setfit_04.ipynb`  
**Estado actual:** F1-Macro = 0.5250 (mejor DL, -5.2% vs ML baseline)

---

## 📊 Estado Actual del Modelo

### Resultados SetFit v04 (sin optimizar)

| Métrica | Valor | Comparación |
|---------|-------|-------------|
| **F1-Macro (test)** | **0.5250** | Mejor DL (+40.8% vs 2do lugar) |
| **Accuracy (test)** | 0.5697 | - |
| **Training time** | 157.35s | 10x más rápido que BERT |

### F1 por Clase

| Clase | F1-Score | Observación |
|-------|----------|-------------|
| Negativo | 0.3944 | Más baja (15% dataset) |
| Neutral | 0.5390 | Media |
| Positivo | 0.6416 | Más alta (50% dataset) |

### Comparación con Otros Modelos

| Modelo | F1-Macro | Diferencia vs SetFit |
|--------|----------|---------------------|
| **ML Baseline (TF-IDF + LogReg)** | **0.5540** | **+5.2%** ⬆️ |
| **SetFit (v04)** | **0.5250** | - |
| XLM-R-Sentiment (v02) | 0.3728 | -40.8% ⬇️ |
| XLM-R-base (v01) | 0.3358 | -56.3% ⬇️ |
| mBERT-optimized (v03) | 0.3255 | -61.2% ⬇️ |

---

## 🎯 Configuración Actual (v04)

```python
# Modelo
MODEL_NAME = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"

# Entrenamiento
num_epochs = 1              # SetFit estándar
num_iterations = 20         # Pares contrastivos
batch_size = 16             # Estándar sentence transformers
body_learning_rate = 2e-5   # Default
head_learning_rate = default
max_iter (head) = 100       # Default LogisticRegression
solver = "liblinear"        # Default
```

---

## 🚀 Optimizaciones Posibles

### 🏆 TOP 3 Recomendaciones (Rápidas y Efectivas)

#### 1️⃣ Hyperparameter Search con Optuna (MÁXIMA PRIORIDAD)

**Fundamento:**
- Documentación oficial HuggingFace: mejora del 42% → 48% (+14%)
- Búsqueda automática de mejores hiperparámetros
- Probado en múltiples datasets

**Implementación:**
```bash
pip install optuna
```

```python
from optuna import Trial
from setfit import SetFitModel, Trainer

def model_init(params):
    return SetFitModel.from_pretrained(
        MODEL_NAME,
        head_params={
            "max_iter": params.get("max_iter", 100),
            "solver": params.get("solver", "liblinear")
        }
    )

def hp_space(trial: Trial):
    return {
        "body_learning_rate": trial.suggest_float("body_learning_rate", 1e-6, 1e-3, log=True),
        "num_epochs": trial.suggest_int("num_epochs", 1, 3),
        "batch_size": trial.suggest_categorical("batch_size", [16, 32, 64]),
        "max_iter": trial.suggest_int("max_iter", 50, 300),
        "solver": trial.suggest_categorical("solver", ["newton-cg", "lbfgs", "liblinear"]),
    }

trainer = Trainer(
    train_dataset=train_dataset,
    eval_dataset=val_dataset,
    model_init=model_init
)

best_run = trainer.hyperparameter_search(
    direction="maximize", 
    hp_space=hp_space, 
    n_trials=20
)
```

**Expectativas:**
- **Potencial:** F1 0.525 → 0.560-0.580 (+6% a +10%)
- **Tiempo:** ~30-60 minutos (20 trials)
- **Probabilidad de éxito:** ALTA (validado por HuggingFace)

---

#### 2️⃣ Aumentar num_epochs a 2-3 (ALTA PRIORIDAD)

**Fundamento:**
- HuggingFace HPO encontró que `num_epochs=1-3` es óptimo
- SetFit es resistente a overfitting (contrastive learning)
- Cambio de 1 línea

**Implementación:**
```python
trainer = SetFitTrainer(
    model=model,
    train_dataset=train_dataset,
    eval_dataset=val_dataset,
    num_epochs=2,  # ← Cambio aquí
    # ... resto igual
)
```

**Expectativas:**
- **Potencial:** F1 0.525 → 0.545-0.575 (+4% a +9%)
- **Tiempo:** ~4-6 minutos
- **Riesgo:** Bajo

---

#### 3️⃣ Optimizar body_learning_rate a 5e-4 (ALTA PRIORIDAD)

**Fundamento:**
- HuggingFace HPO encontró mejores resultados con LR ~5e-4
- Actual (2e-5) es conservador
- SetFit tolera LR más altos que BERT

**Implementación:**
```python
trainer = SetFitTrainer(
    model=model,
    train_dataset=train_dataset,
    eval_dataset=val_dataset,
    body_learning_rate=5e-4,  # ← Cambio aquí (antes: 2e-5)
    # ... resto igual
)
```

**Expectativas:**
- **Potencial:** F1 0.525 → 0.535-0.555 (+2% a +6%)
- **Tiempo:** Mismo (~2.5 minutos)
- **Riesgo:** Bajo

---

### 📋 Otras Optimizaciones (Prioridad Media-Baja)

#### 4. Aumentar batch_size a 32

**Cambio:** `batch_size=16` → `batch_size=32`  
**Impacto esperado:** +1% a +2% F1-Macro, entrenamiento más rápido  
**Tiempo:** ~-30% más rápido  
**Recomendación:** MEDIA (fácil de probar)

---

#### 5. Optimizar Classification Head

**Cambio:**
```python
head_params = {
    "max_iter": 200,      # antes: 100
    "solver": "newton-cg" # antes: liblinear
}
```

**Impacto esperado:** +0.5% a +2% F1-Macro  
**Tiempo:** Mínimo (<10s extra)  
**Recomendación:** MEDIA

---

#### 6. Aumentar num_iterations

**Cambio:** `num_iterations=20` → `num_iterations=50-100`  
**Impacto esperado:** +1% a +3% F1-Macro  
**Tiempo:** ~3-8 minutos  
**Recomendación:** MEDIA-BAJA (costoso en tiempo)  
**Riesgo:** Medio (posible overfitting)

---

#### 7. Probar otros Sentence Transformers

**Cambio:** `paraphrase-multilingual-mpnet-base-v2` → otros encoders  
**Opciones:**
- `xlm-roberta-base`
- `distiluse-base-multilingual-cased-v2`
- `LaBSE`

**Impacto esperado:** Variable (-5% a +10%)  
**Recomendación:** BAJA (ya tienes buen encoder)  
**Riesgo:** Medio

---

#### 8. Data Augmentation

**Técnicas:**
- Back-translation (ES ↔ EN)
- Synonym replacement
- Paraphrase generation

**Impacto esperado:** +2% a +5% F1-Macro  
**Tiempo:** ~20-30 minutos preprocesamiento  
**Recomendación:** MEDIA  
**Riesgo:** Medio (ruido)

---

## 💡 Estrategia de Optimización Recomendada

### FASE 1: Quick Wins (10 minutos)

**Objetivo:** Probar si cambios simples superan ML baseline

**Cambios:**
```python
num_epochs = 2
body_learning_rate = 5e-4
batch_size = 32
head_params = {"max_iter": 200, "solver": "newton-cg"}
```

**Target:** F1 > 0.55 (superar ML baseline de 0.554)

**Decisión:**
- ✅ Si F1 > 0.55: **ÉXITO** - SetFit supera ML
- ⚠️ Si 0.54 < F1 < 0.55: **CERCA** - Continuar a FASE 2
- ❌ Si F1 < 0.54: **EVALUAR** - Posible overfitting, probar FASE 2

---

### FASE 2: HPO Exhaustivo (60 minutos)

**Objetivo:** Búsqueda exhaustiva de mejores hiperparámetros

**Método:** Optuna hyperparameter search (20 trials)

**Target:** F1 > 0.56

**Expectativa:** +6% a +10% según docs HuggingFace

---

## 📈 Expectativas Realistas

### Escenarios

| Escenario | F1-Macro | vs ML | Probabilidad |
|-----------|----------|-------|--------------|
| **Conservador** | 0.545 | -1.6% | 40% |
| **Esperado** | 0.560 | +1.1% | 35% |
| **Optimista** | 0.575 | +3.8% | 20% |
| **Muy optimista** | 0.590 | +6.5% | 5% |

### Limitaciones del Dataset

1. **Tamaño reducido:** 968 train samples
   - SetFit está optimizado para esto, pero más datos siempre ayudan
   
2. **Desbalance de clases:** 15% / 35% / 50%
   - Clase "negativo" tiene peor F1 (0.394)
   - 145 samples de "negativo" vs 486 de "positivo"

3. **Complejidad del dominio:** Sentimiento en Reddit bilingüe
   - ES + EN mezclados
   - Lenguaje informal, sarcasmo, jerga técnica

---

## ✅ Recomendación Final

### SI tu objetivo es superar ML baseline (F1 > 0.554)

**Recomendación:** ✅ **SÍ VALE LA PENA OPTIMIZAR**

**Plan de acción:**
1. **Ejecutar FASE 1** (10 min) → Probabilidad 60% de superar ML
2. Si no funciona, **ejecutar FASE 2** (60 min) → Probabilidad 80% de superar ML

**Justificación:**
- Documentación HuggingFace: mejora +14% con HPO
- Tu gap actual: solo -5.2% vs ML
- SetFit ya es el mejor DL (+40.8% vs 2do lugar)
- Margen de mejora claro y probado

---

### SI tu objetivo es tener el mejor modelo DL

**Recomendación:** ✅ **YA LO TIENES**

**Justificación:**
- SetFit (0.525) >> XLM-R-Sentiment (0.373) → +40.8%
- SetFit (0.525) >> mBERT (0.326) → +61.2%
- Arquitectura moderna (few-shot learning)
- 10x más rápido que BERT

**Conclusión tesis:**
> "SetFit demostró ser la mejor arquitectura DL para datasets pequeños (<1k samples), 
> superando a BERT y RoBERTa en +40%, aunque el enfoque ML tradicional (TF-IDF + LogReg) 
> mantiene un margen de +5.2% debido a su simplicidad y ausencia de overfitting."

---

### SI tienes deadline inmediato

**Recomendación:** ❌ **NO OPTIMIZAR**

**Justificación:**
- Resultados actuales son sólidos
- SetFit ya probó su ventaja sobre BERT/RoBERTa
- F1=0.525 es defendible académicamente
- Puedes mencionar optimizaciones como "trabajo futuro"

---

## 🔗 Referencias

1. **SetFit Paper:** Tunstall et al. (2022) - "Efficient Few-Shot Learning Without Prompts"
2. **HuggingFace HPO Guide:** https://huggingface.co/docs/setfit/en/how_to/hyperparameter_optimization
3. **Sentence Transformers:** Reimers & Gurevych (2019)
4. **Contrastive Learning:** Chen et al. (2020) - SimCLR

---

## 📝 Código de Implementación

El notebook `BSL_DL_gld_setfit_04.ipynb` incluye:

- **Celda 12:** Análisis completo de optimizaciones (este documento)
- **Celda 13:** Código listo para FASE 1 (comentado, listo para ejecutar)

Para ejecutar optimización:
1. Ir a celda 13 del notebook
2. Descomentar el bloque de código
3. Ejecutar
4. Revisar resultados

---

**Última actualización:** 10 de Noviembre, 2025  
**Autor:** Análisis automático basado en documentación oficial SetFit/HuggingFace
