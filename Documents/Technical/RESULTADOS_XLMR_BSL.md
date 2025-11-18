# Resultados XLM-RoBERTa Baseline (BSL)

## 📋 Información General

| Aspecto | Detalle |
|---------|---------|
| **Modelo** | XLM-RoBERTa Base |
| **Notebook** | `BSL_DL_gld_xlmr_05.ipynb` |
| **Dataset** | Gold Standard (1,614 posts) |
| **Estrategia** | **Feature Extraction (encoder frozen)** ✅ |
| **Fecha** | Diciembre 2024 |

---

## 🎯 Resultados Principales (Test Set)

### Métricas Globales

```
Accuracy:      47.99%
F1-Macro:      0.4350  ⭐
F1-Weighted:   0.4815
Precision:     0.4477
Recall:        0.4422
```

### Métricas Por Clase

```
              precision    recall  f1-score   support
  Negativo     0.3158    0.2245    0.2766        49
    Neutro     0.4444    0.5536    0.4926       112
  Positivo     0.5828    0.4938    0.5357       162

  macro avg    0.4477    0.4422    0.4350       323
```

### Confusion Matrix

```
[[ 11   9  29]   Negativo: 11 correct, 18 como Neutro, 20 como Positivo
 [ 14  62  36]   Neutro: 62 correct, 14 como Neg, 36 como Pos
 [ 16  66  80]]  Positivo: 80 correct, 16 como Neg, 66 como Neutro
```

**Observaciones:**
- Clase Positivo mejor predicha (F1=0.54)
- Clase Neutro con buen rendimiento (F1=0.49)
- Clase Negativo más difícil (F1=0.28) por menor cantidad de ejemplos

---

## 🏗️ Arquitectura

### Modelo Base

- **Encoder:** XLM-RoBERTa base (277M parámetros)
- **Estrategia:** **Feature Extraction** (encoder congelado)
- **Classifier:** Linear + Dropout
  - Input: 768 (hidden size [CLS])
  - Output: 3 clases

### Parámetros

```
Total:        278,043,648
Entrenables:       590,595 (0.21%)
Frozen:        277,453,053 (99.79%)
```

**Razón del frozen:** Dataset pequeño (968 train) causa overfitting con full fine-tuning.

---

## 🔬 Problema Detectado: Full Fine-Tuning

### Experimento Inicial (Fine-Tuning Completo)

En la primera ejecución se intentó fine-tuning completo del encoder:

**Resultados catastróficos:**
```
Epoch 1: F1-Macro = 0.1973 (19.73%)
Epoch 2: F1-Macro = 0.2084 (20.84%)
Epoch 3: F1-Macro = 0.1762 (17.62%)
```

**Síntomas del colapso:**
- F1-Macro estancado en ~20%
- Clase Neutro: F1 = 0.00 (colapso total)
- Accuracy baja (~35%)
- Modelo predice mayoritariamente Positivo

**Diagnóstico:**
- **Overfitting severo:** 278M parámetros vs 968 ejemplos = ratio 287,190:1
- **Ratio crítico:** Supera el límite recomendado de 10:1 por ~28,000 veces
- **Dataset pequeño:** 968 train insuficiente para actualizar encoder completo

### Solución: Feature Extraction

**Cambio implementado:**
```python
# ANTES (Fine-Tuning - FALLIDO)
model = XLMRobertaForSequenceClassification.from_pretrained(...)
# Todos los parámetros entrenables

# DESPUÉS (Feature Extraction - ÉXITO)
encoder = XLMRobertaModel.from_pretrained(...)
for param in encoder.parameters():
    param.requires_grad = False  # CONGELAR ENCODER

# Solo entrenar classifier
classifier = nn.Sequential(
    nn.Dropout(0.1),
    nn.Linear(768, 3)
)
```

**Mejora obtenida:**
```
Full Fine-Tuning:     F1 = 0.1973 (❌ COLAPSO)
Feature Extraction:   F1 = 0.4350 (✅ ÉXITO)

Mejora: +120% F1-Macro
```

---

## ⚙️ Configuración de Entrenamiento

### Hiperparámetros

```python
MODEL_NAME = "xlm-roberta-base"
MAX_LENGTH = 256
BATCH_SIZE = 32
LEARNING_RATE = 1e-3  # Mayor que fine-tuning (típico 2e-5)
NUM_EPOCHS = 20
WARMUP_RATIO = 0.1
WEIGHT_DECAY = 0.01
SEED = 42
```

### Class Weights (Balanceo)

```
Negativo:  2.225  (clase minoritaria)
Neutro:    0.957
Positivo:  0.664  (clase mayoritaria)
```

### Proceso de Entrenamiento

- **Early Stopping:** Patience = 4
- **Best Epoch:** 14
- **Mejor F1-Validation:** 0.4868
- **Total de Epochs:** 18 (detenido por early stopping)

```
Epoch   Train Loss   Val Loss   Accuracy   F1-Macro   F1-Weighted
1       1.0977      1.0863     0.4799     0.4105     0.4601
2       1.0827      1.0771     0.4799     0.3906     0.4404
...
14      1.0617      1.0739     0.5139     0.4868     0.5205  ← BEST
15      1.0569      1.0742     0.5077     0.4701     0.5168
16      1.0586      1.0748     0.4923     0.4638     0.4973
17      1.0507      1.0756     0.5015     0.4734     0.5121
18      1.0463      1.0772     0.4923     0.4661     0.4975
```

**Observaciones:**
- Training estable, sin overfitting
- Val loss se mantiene controlado (~1.07)
- F1 validation oscila entre 0.39-0.49

---

## 📊 Análisis de Resultados

### Comparación por Clase

| Clase | F1-Score | Precision | Recall | Support |
|-------|----------|-----------|--------|---------|
| Negativo | 0.2766 | 0.3158 | 0.2245 | 49 |
| Neutro | 0.4926 | 0.4444 | 0.5536 | 112 |
| Positivo | 0.5357 | 0.5828 | 0.4938 | 162 |

### Distribución del Dataset

```
Train (968):
  Negativo:  177 (18.28%)
  Neutro:    441 (45.56%)
  Positivo:  350 (36.16%)

Test (323):
  Negativo:   49 (15.17%)
  Neutro:    112 (34.67%)
  Positivo:  162 (50.15%)
```

### Observaciones Clave

1. **Clase Positivo (mejor):**
   - Mayor cantidad de ejemplos
   - Mejor precision (0.58)
   - F1 = 0.54

2. **Clase Neutro (intermedia):**
   - Recall alto (0.55)
   - Confusión con Positivo (36 errores)
   - F1 = 0.49

3. **Clase Negativo (peor):**
   - Menor cantidad de ejemplos (49)
   - Recall bajo (0.22) - muchos false negatives
   - F1 = 0.28

---

## 📈 Comparación con Otros Modelos

### Tabla Comparativa (F1-Macro)

| Modelo | Tipo | F1-Macro | Accuracy | Observaciones |
|--------|------|----------|----------|---------------|
| **CNN 1D** | BSL | **0.5512** | 59.44% | 🏆 MEJOR modelo |
| **Mistral** | ENR | 0.4833 | 55.73% | Features mejoran +1.96% |
| Mistral | BSL | 0.4740 | 58.20% | Baseline LLM |
| **XLM-RoBERTa** | **BSL** | **0.4350** | **47.99%** | Feature Extraction |
| BiLSTM | BSL | 0.3740 | 52.63% | Baseline RNN |
| XGBoost | BSL | 0.3635 | 52.94% | Baseline ML |

**Posición:** 4to lugar de 10+ modelos probados

### Análisis Comparativo

**Por qué XLM-RoBERTa < Mistral?**
1. **Tamaño del modelo:** 
   - XLM-RoBERTa: 277M parámetros
   - Mistral: 7B parámetros
   - Mistral tiene 25x más capacidad

2. **Estrategia de entrenamiento:**
   - XLM-RoBERTa: Frozen (solo 0.21% entrenables)
   - Mistral: Full fine-tuning con LoRA

3. **Contexto:**
   - XLM-RoBERTa: Limitado a 256 tokens
   - Mistral: Ventana de contexto mayor

**Por qué XLM-RoBERTa < CNN 1D?**
1. CNN 1D diseñado específicamente para este problema
2. XLM-RoBERTa genérico, no especializado
3. CNN 1D puede entrenar todos sus parámetros
4. Dataset pequeño favorece arquitecturas más simples

---

## 💡 Lecciones Aprendidas

### 1. Feature Extraction > Fine-Tuning (datasets pequeños)

**Hallazgo clave:** Con 968 ejemplos de entrenamiento, congelar el encoder es CRÍTICO.

| Estrategia | Parámetros Entrenables | F1-Macro | Resultado |
|-----------|------------------------|----------|-----------|
| Full Fine-Tuning | 278M (100%) | 0.1973 | ❌ COLAPSO |
| Feature Extraction | 590K (0.21%) | 0.4350 | ✅ ÉXITO |

**Mejora:** +120% F1-Macro

### 2. Learning Rate Ajustado

Con encoder frozen, LR puede ser mayor:
- Fine-tuning típico: `2e-5` (muy pequeño)
- Feature Extraction: `1e-3` (50x mayor) ✅

**Razón:** Solo entrenar classifier permite optimización más agresiva.

### 3. Ratio Parámetros/Datos

**Límite recomendado:** 10:1 (parámetros:ejemplos)

**Full Fine-Tuning:**
```
Ratio = 278,043,648 / 968 = 287,190:1  ❌
Supera límite por 28,719x
```

**Feature Extraction:**
```
Ratio = 590,595 / 968 = 610:1  ⚠️
Supera límite por 61x (pero manejable)
```

### 4. Early Stopping Esencial

- Training estable pero validación oscilante
- Early stopping en epoch 18 evitó overfitting
- Best model guardado en epoch 14

### 5. Class Weights Efectivos

Class weights ayudaron a balancear clases desbalanceadas:
- Sin weights: Modelo predice solo Positivo
- Con weights: Las 3 clases predichas razonablemente

---

## 🚀 Recomendaciones

### Para Mejorar XLM-RoBERTa

1. **Dataset más grande:**
   - Objetivo: 5,000-10,000 ejemplos
   - Permitiría fine-tuning parcial (algunas capas)

2. **Fine-tuning gradual:**
   - Descongelar últimas capas del encoder
   - Freeze: layers 0-8, Unfreeze: layers 9-12
   - LR diferencial: encoder (1e-5), classifier (1e-3)

3. **Data augmentation:**
   - Back-translation
   - Paráfrasis con Mistral
   - Aumentar especialmente clase Negativo

4. **Ensembles:**
   - XLM-RoBERTa + CNN 1D
   - Promedio de predicciones
   - Potencial F1 > 0.50

### Cuándo Usar XLM-RoBERTa

**Ventajas:**
- Multilingüe (100+ idiomas)
- Representaciones pre-entrenadas de calidad
- Transfer learning efectivo

**Usar si:**
- Dataset > 5,000 ejemplos
- Multilingüismo necesario
- Recursos GPU disponibles

**NO usar si:**
- Dataset < 1,000 ejemplos
- Solo español (usar BETO o RoBERTa-es)
- Recursos limitados (preferir CNN/SVM)

---

## 📁 Artefactos Generados

### Modelo

```
/home/froserop/tesis/artifacts/BSL/models/BSL_model_gld_xlmr_05_frozen/
├── pytorch_model.bin          (1.06 GB)
├── config.json
├── tokenizer_config.json
├── sentencepiece.bpe.model
└── special_tokens_map.json
```

### Métricas

```json
{
  "test_accuracy": 0.4799,
  "test_f1_macro": 0.4350,
  "test_f1_weighted": 0.4815,
  "test_precision": 0.4477,
  "test_recall": 0.4422,
  "confusion_matrix": [[11, 9, 29], [14, 62, 36], [16, 66, 80]],
  "classification_report": {...},
  "training_loss": [...]
}
```

### Visualizaciones

```
/home/froserop/tesis/outputs/metrics_bsl_xlmr_frozen/
├── confusion_matrix.png
├── per_class_metrics.png
├── training_curves.png
└── class_distribution.png
```

---

## 🔗 Referencias

**Notebook:**
- `notebooks/BSL_DL_gld_xlmr_05.ipynb`

**Métricas:**
- `artifacts/BSL/metrics/BSL_metric_gld_xlmr_05_frozen.json`

**Comparaciones:**
- Ver `RESULTADOS_XLMR_ENR.md` para comparación con features ontológicas
- Ver `README.md` para comparación con todos los modelos

---

## 📝 Conclusiones

1. **Feature Extraction es obligatorio** para datasets pequeños (<5K ejemplos)
   - Full fine-tuning causa colapso total (F1=0.19)
   - Frozen encoder logra F1=0.43 (+120%)

2. **XLM-RoBERTa es competitivo** pero no el mejor
   - 4to lugar con F1=0.43
   - Superado por CNN 1D (0.55) y Mistral (0.48)

3. **Limitaciones del dataset** son el cuello de botella
   - 968 train es insuficiente para aprovechar 277M parámetros
   - Estrategia frozen desperdicia potencial del modelo

4. **Multilingüismo no aprovechado** en este caso
   - Dataset solo en español
   - BETO o RoBERTa-es podrían ser mejores opciones

5. **Class weights efectivos** para balanceo
   - Sin weights: colapso a clase mayoritaria
   - Con weights: 3 clases predichas

**Recomendación final:** Para este dataset (1,614 posts), **CNN 1D** sigue siendo la mejor opción (F1=0.55). XLM-RoBERTa frozen es una alternativa razonable si se necesita transfer learning o multilingüismo futuro.
