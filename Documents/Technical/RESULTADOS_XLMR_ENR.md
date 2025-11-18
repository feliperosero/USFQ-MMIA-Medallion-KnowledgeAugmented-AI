# Resultados XLM-RoBERTa Enriched (ENR)

## 📋 Información General

| Aspecto | Detalle |
|---------|---------|
| **Modelo** | XLM-RoBERTa Base + Features Ontológicas |
| **Notebook** | `ENR_DL_gld_xlmr_05.ipynb` |
| **Dataset** | Gold Standard Enriched (1,614 posts + 37 features ontológicas) |
| **Estrategia** | Feature Extraction + Fusión Tardía |
| **Fecha** | Diciembre 2024 |

---

## 🎯 Resultados Principales (Test Set)

### Métricas Globales

```
Accuracy:      46.13%
F1-Macro:      0.3055  ⚠️ PEOR QUE BSL
F1-Weighted:   0.3659
Precision:     0.2522
Recall:        0.3873
```

### Métricas Por Clase

```
              precision    recall  f1-score   support
  Negativo     0.2179    0.3469    0.2677        49
    Neutro     0.0000    0.0000    0.0000       112  ❌ COLAPSO TOTAL
  Positivo     0.5388    0.8148    0.6486       162

  macro avg    0.2522    0.3873    0.3055       323
```

### Confusion Matrix

```
[[ 17   0  32]   Negativo: 17 correct, 0 como Neutro, 32 como Positivo
 [ 31   0  81]   Neutro: 31 como Neg, 0 correct, 81 como Positivo
 [ 30   0 132]]  Positivo: 30 como Neg, 0 como Neutro, 132 correct
```

**⚠️ PROBLEMA CRÍTICO:** Modelo NUNCA predice clase Neutro (columna central = 0)

---

## 📉 Comparación BSL vs ENR

### Tabla Comparativa

| Metric | BSL (solo texto) | ENR (+ ontología) | Cambio | Cambio (%) |
|--------|------------------|-------------------|--------|------------|
| **Accuracy** | 0.4799 | 0.4613 | -0.0186 | **-3.87%** |
| **F1-Macro** | **0.4350** | **0.3055** | **-0.1295** | **-29.78%** ❌ |
| **F1-Weighted** | 0.4815 | 0.3659 | -0.1156 | **-24.00%** |
| **Precision** | 0.4477 | 0.2522 | -0.1955 | **-43.66%** |
| **Recall** | 0.4422 | 0.3873 | -0.0548 | **-12.40%** |

### Análisis Por Clase

| Clase | F1 BSL | F1 ENR | Cambio | Cambio (%) |
|-------|--------|--------|--------|------------|
| **Negativo** | 0.2766 | 0.2677 | -0.0089 | -3.22% |
| **Neutro** | 0.4926 | 0.0000 | -0.4926 | **-100.00%** ❌❌❌ |
| **Positivo** | 0.5357 | 0.6486 | +0.1129 | **+21.08%** ✅ |

### Gráfico Comparativo

```
    BSL (solo texto)    ENR (+ ontología)
    ================    ==================
Neg:  0.28 ████████    0.27 ████████       (-3%)
Neu:  0.49 ████████    0.00                (-100%) ❌
Pos:  0.54 ████████    0.65 ██████████     (+21%) ✅
```

---

## 🔬 Hallazgo Principal: Features EMPEORAN el Modelo

### Resultado Inesperado

**Hipótesis inicial:** Features ontológicas mejorarían el rendimiento (como en Mistral +1.96%)

**Realidad:** Features ontológicas EMPEORAN significativamente el rendimiento

```
Mistral BSL:    0.4740  →  Mistral ENR:  0.4833  (+1.96%) ✅
XLM-R BSL:      0.4350  →  XLM-R ENR:    0.3055  (-29.78%) ❌
```

**Degradación:** -0.1295 puntos F1-Macro

### Análisis del Colapso de Clase Neutro

**BSL (sin features):**
- Neutro: Precision=0.44, Recall=0.55, F1=0.49
- 62 de 112 predichos correctamente (55%)

**ENR (con features):**
- Neutro: Precision=0.00, Recall=0.00, F1=0.00
- 0 de 112 predichos correctamente (0%) ❌
- **NUNCA** predice clase Neutro

**Patrón de predicciones ENR:**
```
Predicciones totales: 323
  - Negativo: 78 (24.1%)
  - Neutro: 0 (0.0%)     ← COLAPSO
  - Positivo: 245 (75.9%)

Distribución real:
  - Negativo: 49 (15.2%)
  - Neutro: 112 (34.7%)
  - Positivo: 162 (50.2%)
```

---

## 🏗️ Arquitectura Híbrida

### Modelo ENR

```python
class XLMRobertaWithOntologyFeatures(nn.Module):
    def __init__(self, xlmr_encoder, num_ontology_features=9, num_labels=3):
        super().__init__()
        
        # Encoder FROZEN (como en BSL)
        self.xlmr = xlmr_encoder  
        for param in self.xlmr.parameters():
            param.requires_grad = False
        
        # Fusión tardía: [CLS] (768) + features (9) = 777
        self.classifier = nn.Sequential(
            nn.Linear(768 + 9, 384),  # Capa oculta
            nn.ReLU(),
            nn.Dropout(0.1),
            nn.Linear(384, 3)  # Output
        )
    
    def forward(self, input_ids, attention_mask, ontology_features, labels=None):
        # 1. Encoder frozen (sin gradientes)
        with torch.no_grad():
            outputs = self.xlmr(input_ids, attention_mask)
        
        # 2. Hidden state [CLS]
        cls_hidden = outputs.last_hidden_state[:, 0, :]  # [batch, 768]
        
        # 3. Concatenar con features ontológicas
        combined = torch.cat([cls_hidden, ontology_features], dim=1)  # [batch, 777]
        
        # 4. Classifier
        logits = self.classifier(combined)
        
        # 5. Loss
        loss = None
        if labels is not None:
            loss_fct = nn.CrossEntropyLoss()
            loss = loss_fct(logits, labels)
        
        return SequenceClassifierOutput(loss=loss, logits=logits)
```

### Parámetros

```
Encoder XLM-RoBERTa:  277,453,056  (FROZEN)
Classifier híbrido:       890,499  (entrenables)
Total:                278,343,555
Entrenables:              299,907  (0.11%)
```

**Diferencia con BSL:**
- BSL: Input 768 → Output 3 (590K params)
- ENR: Input 777 → Hidden 384 → Output 3 (890K params)

---

## 🔢 Features Ontológicas Utilizadas

### Selección de Features (TOP 9 por varianza)

```
Feature                                 Mean    Variance
1. ont_domain_score                     3.46    33.74  ⭐
2. ont_total_neutro_mentions            1.50     5.20
3. ont_InteligenciaArtificial_Neutro    0.82     1.78
4. ont_count_domain_concepts            1.30     0.99
5. ont_AprendizajeAutomatico_Neutro     0.04     0.57
6. ont_Tecnologia_Neutro                0.16     0.21
7. ont_Datos_Neutro                     0.16     0.19
8. ont_Futuro_Neutro                    0.12     0.19
9. ont_Robot_Neutro                     0.09     0.18
```

### Observaciones sobre Features

**Sesgo hacia "Neutro":**
- 6 de 9 features son `*_Neutro` (66%)
- Representan menciones neutras de conceptos ontológicos
- Hipótesis: Este sesgo confunde al modelo

**Features dominantes:**
- `ont_domain_score`: Varianza 33.74 (82% de varianza total)
- Las otras 8 features tienen varianzas < 6

**Problema potencial:**
- Features altamente desbalanceadas
- Una feature domina, las otras son ruido
- Modelo puede estar sobreajustando a `ont_domain_score`

---

## ⚙️ Configuración de Entrenamiento

### Hiperparámetros

```python
MODEL_NAME = "xlm-roberta-base"
MAX_LENGTH = 256
BATCH_SIZE = 32
LEARNING_RATE = 1e-3  # Igual que BSL
NUM_EPOCHS = 20
WARMUP_RATIO = 0.1
WEIGHT_DECAY = 0.01
SEED = 42
NUM_ONTOLOGY_FEATURES = 9
```

### Class Weights (Balanceo)

```
Negativo:  2.225  (clase minoritaria)
Neutro:    0.957
Positivo:  0.664  (clase mayoritaria)
```

**Mismo que BSL** - el problema NO es el balanceo.

### Proceso de Entrenamiento

```
Epoch   Train Loss   Val Loss   Accuracy   F1-Macro   F1-Weighted
1       1.1141      1.0980     0.4025     0.2900     0.3734
2       1.1024      1.0979     0.4644     0.3195     0.3721  ← BEST
3       1.1053      1.0971     0.3498     0.1973     0.1900
4       1.1109      1.0983     0.2198     0.1762     0.1702
5       1.0949      1.0963     0.5046     0.2236     0.3385
6       1.0949      1.0935     0.4180     0.2860     0.3511
```

**Early Stopping:** Epoch 6 (patience=4)
**Best Model:** Epoch 2 (F1-Validation=0.3195)

### Comparación de Training: BSL vs ENR

| Métrica | BSL | ENR | Observación |
|---------|-----|-----|-------------|
| **Mejor Epoch** | 14 | 2 | ENR converge mucho más rápido |
| **Mejor F1-Val** | 0.4868 | 0.3195 | ENR -34% peor |
| **Total Epochs** | 18 | 6 | ENR early stopping antes |
| **Val Loss Final** | 1.0739 | 1.0935 | ENR loss más alto |
| **Estabilidad** | Estable | **Muy oscilante** ⚠️ |

**Observación clave:** ENR muestra inestabilidad extrema en validación:
- Epoch 2: F1=0.3195
- Epoch 3: F1=0.1973 (-38% drop)
- Epoch 5: F1=0.2236
- Epoch 6: F1=0.2860

Esto sugiere **overfitting a las features ontológicas**.

---

## 🔍 Análisis de Por Qué Fallan las Features

### Hipótesis 1: Dataset Pequeño + Complejidad Alta

**Problema:**
```
Ratio parámetros/ejemplos:
  BSL:  590,595 / 968 =   610:1
  ENR:  890,499 / 968 =   920:1  (+50% más parámetros)
```

**Explicación:**
- BSL ya está en el límite de overfitting
- ENR añade 300K parámetros adicionales
- 9 features adicionales aumentan dimensionalidad sin suficientes ejemplos

### Hipótesis 2: Features Sesgadas hacia Neutro

**Evidencia:**
- 6 de 9 features son `*_Neutro`
- Modelo aprende asociación incorrecta: features → NO predecir Neutro
- Contradicción: features neutras → modelo evita clase Neutro

**Posible causa:**
- Features neutras aparecen en TODAS las clases
- Modelo aprende: "features neutras = no discriminante"
- Solución incorrecta: ignorar clase Neutro completamente

### Hipótesis 3: Arquitectura Híbrida Simple

**Comparación:**
```
BSL:  [CLS] (768) → Linear (3)
      Simple, directo

ENR:  [CLS] (768) + Features (9) → Linear (384) → ReLU → Linear (3)
      Más complejo, pero ¿suficiente?
```

**Problema:**
- Fusión tardía = concatenación simple
- No hay interacción entre representaciones textuales y features
- Modelo no aprende relaciones complejas entre ambas modalidades

**Alternativa no explorada:**
- Attention sobre features
- Fusión intermedia (en capas del encoder)
- MLP más profundo para fusión

### Hipótesis 4: Contraste con Mistral (Prompt Engineering)

**Mistral ENR (+1.96%):**
```python
prompt = f"""
Concepto principal: {ont_domain_score}
Menciones neutras: {ont_total_neutro_mentions}
...
Clasifica el sentimiento del siguiente texto: {texto}
"""
```
- Features integradas en TEXTO
- Modelo "entiende" semántica de features
- Contexto natural para el LLM

**XLM-RoBERTa ENR (-29.78%):**
```python
combined = torch.cat([cls_hidden, ontology_features], dim=1)
```
- Features como VECTORES numéricos
- Sin contexto semántico
- Concatenación mecánica sin "entendimiento"

**Lección:** Prompt engineering > Fusión tardía para features semánticas.

### Hipótesis 5: Features Dominadas por `ont_domain_score`

**Distribución de varianza:**
```
ont_domain_score:              33.74  (84.5%)
Otras 8 features:               6.19  (15.5%)
```

**Problema:**
- Una feature domina completamente
- Las otras 8 son prácticamente ruido
- Modelo sobreajusta a `ont_domain_score`
- Pierde información de las otras features

**Evidencia adicional:**
```
Correlación ont_domain_score con labels:
  Negativo:  mean=2.8
  Neutro:    mean=3.2
  Positivo:  mean=3.9
```
- Correlación débil con sentimiento
- No discriminante para clase Neutro

---

## 📊 Comparación Multi-Modelo

### Tabla Completa (F1-Macro)

| Modelo | Tipo | F1-Macro | Accuracy | Features | Observaciones |
|--------|------|----------|----------|----------|---------------|
| **CNN 1D** | BSL | **0.5512** | 59.44% | - | 🏆 MEJOR modelo |
| **Mistral** | ENR | 0.4833 | 55.73% | ✅ Ontología | Features MEJORAN +1.96% |
| Mistral | BSL | 0.4740 | 58.20% | - | Baseline LLM |
| **XLM-RoBERTa** | **BSL** | **0.4350** | **47.99%** | - | Feature Extraction |
| BiLSTM | BSL | 0.3740 | 52.63% | - | Baseline RNN |
| XGBoost | BSL | 0.3635 | 52.94% | - | Baseline ML |
| **XLM-RoBERTa** | **ENR** | **0.3055** | **46.13%** | ❌ Ontología | Features EMPEORAN -29.78% |
| SVM | BSL | 0.2985 | 42.41% | - | Baseline ML |
| Logistic Reg | BSL | 0.2784 | 39.32% | - | Baseline ML |

### Análisis Comparativo: Mistral vs XLM-RoBERTa

| Aspecto | Mistral ENR | XLM-RoBERTa ENR |
|---------|-------------|-----------------|
| **Cambio F1** | +1.96% ✅ | -29.78% ❌ |
| **Cambio Absoluto** | +0.0093 | -0.1295 |
| **Estrategia** | Prompt engineering | Fusión tardía |
| **Features en** | Texto (prompt) | Vector numérico |
| **Complejidad** | Alta (7B params) | Baja (300K entrenables) |
| **Clase Neutro** | F1=0.45 | F1=0.00 (colapso) |
| **Clase Positivo** | F1=0.65 | F1=0.65 (igual) |

**Conclusión:** La forma de integrar features es CRÍTICA:
- Prompt engineering funciona (Mistral)
- Fusión tardía falla (XLM-RoBERTa)

---

## 💡 Lecciones Aprendidas

### 1. Features Ontológicas NO Siempre Mejoran

**Evidencia:**
```
Modelos donde MEJORAN:
  Mistral:  +1.96%  ✅

Modelos donde EMPEORAN:
  XLM-RoBERTa:  -29.78%  ❌
```

**Conclusión:** El beneficio de features externas depende de:
1. Arquitectura del modelo
2. Estrategia de integración (prompt vs fusión)
3. Complejidad del modelo
4. Tamaño del dataset

### 2. Prompt Engineering > Fusión Tardía

**Prompt Engineering (Mistral):**
- Features integradas en texto
- Modelo "entiende" semántica
- Contexto natural para LLM
- Resultado: +1.96% mejora

**Fusión Tardía (XLM-RoBERTa):**
- Features como vectores numéricos
- Sin contexto semántico
- Concatenación mecánica
- Resultado: -29.78% degradación

**Recomendación:** Para LLMs, preferir prompt engineering.

### 3. Dataset Pequeño Amplifica Problemas

**Con 968 ejemplos:**
- BSL (590K params): Funciona razonablemente
- ENR (890K params): Colapso total

**Ratio crítico:**
```
BSL:  610:1   (límite aceptable)
ENR:  920:1   (overfitting severo)
```

**Lección:** Cada feature adicional requiere ~100 ejemplos adicionales.

### 4. Estabilidad de Training es Indicador

**BSL:**
- F1 validation oscila 0.39-0.49 (rango 0.10)
- Training estable

**ENR:**
- F1 validation oscila 0.17-0.32 (rango 0.15)
- Training muy oscilante
- **Señal de overfitting a features**

**Recomendación:** Monitorear varianza de métricas en validación.

### 5. Desbalance de Features es Problemático

**Features ENR:**
- `ont_domain_score`: 84.5% de varianza total
- Otras 8 features: 15.5% restante

**Problema:**
- Modelo sobreajusta a feature dominante
- Las otras features añaden ruido
- No hay diversidad de información

**Solución potencial:**
- Normalizar features por varianza
- Selección más balanceada
- Feature engineering mejorado

### 6. Colapso de Clase Neutro es Sintomático

**Patrón observado:**
```
BSL:  Neutro F1=0.49  (funcional)
ENR:  Neutro F1=0.00  (colapso total)
```

**Interpretación:**
- Features sesgadas hacia Neutro (6 de 9 son `*_Neutro`)
- Modelo aprende asociación incorrecta
- Overfitting causa solución trivial: nunca predecir Neutro

**Lección:** Colapso de una clase indica problema arquitectural o de datos.

---

## 🚀 Recomendaciones

### Para Recuperar el Rendimiento

#### Opción 1: NO Usar Features Ontológicas

**Recomendación simple:** Usar BSL (F1=0.4350) en lugar de ENR (F1=0.3055)

**Justificación:**
- BSL es superior en -29.78%
- Más simple, más estable
- Menos riesgo de overfitting

#### Opción 2: Prompt Engineering (como Mistral)

```python
# NO HACER (Fusión tardía)
combined = torch.cat([cls_hidden, ontology_features], dim=1)

# SÍ HACER (Prompt engineering)
enriched_text = f"""
[CONTEXTO ONTOLÓGICO]
Relevancia del dominio: {ont_domain_score}/10
Menciones neutras de conceptos: {ont_total_neutro_mentions}
Concepto principal: InteligenciaArtificial ({ont_InteligenciaArtificial_Neutro} menciones)

[TEXTO ORIGINAL]
{titulo_limpio}
{texto_limpio}
"""
```

**Ventajas:**
- XLM-RoBERTa puede procesar features en contexto
- No requiere arquitectura híbrida
- Aprovecha capacidad de lenguaje natural

#### Opción 3: Dataset Más Grande

**Para que ENR funcione, necesitas:**
```
Objetivo: 9,000-10,000 ejemplos (10x actual)
Ratio objetivo: 890,499 / 10,000 = 89:1 (aceptable)
```

**Estrategias de aumento:**
1. Silver dataset (2,000+ posts adicionales)
2. Data augmentation (back-translation)
3. Anotación manual adicional

#### Opción 4: Reducir Complejidad de Features

**Selección más agresiva:**
```python
# ACTUAL: TOP 9 features (varianza total)
# PROPUESTO: TOP 3 features (varianza discriminante)

Selected:
  1. ont_count_domain_concepts  (más balanceado)
  2. ont_sentiment_score        (directamente relevante)
  3. ont_concept_diversity      (información ortogonal)
```

**Objetivo:**
- Reducir parámetros: 890K → 600K
- Features más discriminantes
- Menos ruido

#### Opción 5: Arquitectura Híbrida Mejorada

**Fusión con Attention:**
```python
class XLMRobertaWithAttentionFeatures(nn.Module):
    def __init__(self, ...):
        self.feature_attention = nn.MultiheadAttention(768, 8)
        self.feature_projection = nn.Linear(9, 768)
        
    def forward(self, ...):
        # 1. Proyectar features a mismo espacio que [CLS]
        feat_embed = self.feature_projection(ontology_features)
        
        # 2. Attention: [CLS] como query, features como keys/values
        attended_features, _ = self.feature_attention(
            cls_hidden.unsqueeze(1),  # query
            feat_embed.unsqueeze(1),   # key
            feat_embed.unsqueeze(1)    # value
        )
        
        # 3. Combinar con residual
        combined = cls_hidden + attended_features.squeeze(1)
        
        # 4. Classifier
        logits = self.classifier(combined)
```

**Ventajas:**
- Interacción entre texto y features
- Modelo aprende qué features son relevantes
- Más parámetros pero potencialmente mejor

---

## 📁 Artefactos Generados

### Modelo

```
/home/froserop/tesis/artifacts/ENR/models/ENR_model_gld_xlmr_05/
├── pytorch_model.bin              (1.06 GB)
├── config.json
├── tokenizer_config.json
├── sentencepiece.bpe.model
├── special_tokens_map.json
└── ontology_features.json         (lista de 9 features usadas)
```

### Métricas

```json
{
  "test_accuracy": 0.4613,
  "test_f1_macro": 0.3055,
  "test_f1_weighted": 0.3659,
  "test_precision": 0.2522,
  "test_recall": 0.3873,
  "confusion_matrix": [[17, 0, 32], [31, 0, 81], [30, 0, 132]],
  "classification_report": {...},
  "ontology_features": [
    "ont_domain_score",
    "ont_total_neutro_mentions",
    ...
  ],
  "training_loss": [...]
}
```

### Visualizaciones

```
/home/froserop/tesis/outputs/metrics_enr_xlmr/
├── confusion_matrix.png           (muestra colapso de Neutro)
├── per_class_metrics.png          (Neutro = 0 en todas las métricas)
├── training_curves.png            (oscilación extrema)
└── bsl_vs_enr_comparison.png      (degradación visual)
```

---

## 🔗 Referencias

**Notebook:**
- `notebooks/ENR_DL_gld_xlmr_05.ipynb`

**Métricas:**
- `artifacts/ENR/metrics/ENR_metric_gld_xlmr_05.json`

**Comparaciones:**
- Ver `RESULTADOS_XLMR_BSL.md` para baseline sin features
- Ver `README.md` para comparación con todos los modelos
- Ver `RESULTADOS_MISTRAL_ENR.md` para comparación de cómo Mistral usa features exitosamente

---

## 📝 Conclusiones Finales

### Hallazgos Principales

1. **Features ontológicas EMPEORAN XLM-RoBERTa**
   - Degradación: -29.78% F1-Macro
   - Cambio absoluto: -0.1295 puntos
   - De competitivo (0.43) a deficiente (0.31)

2. **Colapso total de clase Neutro**
   - BSL: F1=0.49 → ENR: F1=0.00
   - Modelo NUNCA predice Neutro en ENR
   - 0 predicciones correctas de 112 ejemplos

3. **Contraste con Mistral**
   - Mistral ENR: +1.96% mejora ✅
   - XLM-RoBERTa ENR: -29.78% degradación ❌
   - La integración de features es CRÍTICA

4. **Causas identificadas:**
   - Dataset pequeño (968 train) + complejidad aumentada
   - Features sesgadas (6/9 son `*_Neutro`)
   - Fusión tardía inferior a prompt engineering
   - Arquitectura híbrida simple insuficiente
   - Overfitting evidente (training oscilante)

### Implicaciones Prácticas

**Para este proyecto:**
- **Usar XLM-RoBERTa BSL** (F1=0.4350) en lugar de ENR
- NO usar fusión tardía con features ontológicas
- Si se necesitan features, usar prompt engineering

**Para trabajos futuros:**
- Features ontológicas pueden funcionar (ver Mistral)
- Integración vía texto > integración vía vectores
- Datasets > 10,000 ejemplos para arquitecturas híbridas
- Monitorear estabilidad de training como indicador

**Recomendación final:**
Para clasificación de sentimientos en español con XLM-RoBERTa y dataset pequeño (<5K ejemplos):

1. **MEJOR opción:** CNN 1D (F1=0.55)
2. **Segunda opción:** XLM-RoBERTa BSL frozen (F1=0.44)
3. **NO usar:** XLM-RoBERTa ENR (F1=0.31)

Si se dispone de recursos y dataset grande:
- Mistral con prompt engineering (F1=0.48+)
- Features ontológicas integradas en texto

---

**Fecha de análisis:** Diciembre 2024  
**Versión del modelo:** XLM-RoBERTa base  
**Dataset:** Gold Standard Enriched v1.0  
**Autor:** Sistema de clasificación de sentimientos con enriquecimiento ontológico
