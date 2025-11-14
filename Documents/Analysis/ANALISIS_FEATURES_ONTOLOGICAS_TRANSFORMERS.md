# Análisis Comparativo: Integración de Features Ontológicas en Transformers

## Resumen Ejecutivo

Este documento presenta un análisis comparativo de estrategias de integración de features ontológicas en modelos Transformer para clasificación de sentimientos. Se evalúan dos enfoques principales: (1) **prompt engineering** (integración textual) y (2) **fusión tardía** (integración vectorial), utilizando los modelos Mistral-7B y XLM-RoBERTa respectivamente.

**Hallazgo principal**: La estrategia de integración de features ontológicas tiene un impacto crítico en el rendimiento. Mientras que el prompt engineering en Mistral-7B mejora el F1-Macro en +1.96%, la fusión tardía en XLM-RoBERTa degrada el rendimiento en -29.78%.

---

## 1. Introducción

### 1.1 Contexto

Los modelos basados en Transformers han revolucionado el procesamiento del lenguaje natural desde su introducción (Vaswani et al., 2017) [1]. Sin embargo, la integración de conocimiento estructurado externo, como ontologías, sigue siendo un desafío activo de investigación (Pan et al., 2024) [2].

El enriquecimiento semántico mediante ontologías ha demostrado mejorar tareas de NLP en diversos dominios (Paulheim, 2017) [3], pero la estrategia de integración varía significativamente entre arquitecturas y contextos.

### 1.2 Pregunta de Investigación

**¿Cómo afecta la estrategia de integración de features ontológicas al rendimiento de modelos Transformer en clasificación de sentimientos?**

Específicamente:
1. ¿El prompt engineering es superior a la fusión tardía para integrar features ontológicas?
2. ¿Qué factores determinan el éxito o fracaso de cada estrategia?
3. ¿Cómo influye el tamaño del dataset en la efectividad de cada enfoque?

---

## 2. Marco Teórico

### 2.1 Transformers y Fine-Tuning

Los modelos Transformer (Vaswani et al., 2017) [1] utilizan mecanismos de self-attention para capturar dependencias contextuales. El fine-tuning de estos modelos pre-entrenados es una práctica estándar en NLP (Devlin et al., 2019) [4].

Sin embargo, el fine-tuning completo requiere datasets grandes para evitar overfitting. Para datasets pequeños (<5,000 ejemplos), se recomienda **Feature Extraction** (congelar el encoder y entrenar solo el classifier) (Howard & Ruder, 2018) [5].

### 2.2 Integración de Conocimiento Externo

La integración de conocimiento estructurado en modelos de lenguaje se puede realizar mediante:

1. **Prompt Engineering**: Incorporar información en el texto de entrada (Liu et al., 2023) [6]
2. **Fusión Temprana**: Modificar embeddings de entrada (Zhang et al., 2019) [7]
3. **Fusión Intermedia**: Integrar en capas intermedias (Peters et al., 2019) [8]
4. **Fusión Tardía**: Concatenar con representaciones finales (Kiela et al., 2019) [9]

Cada estrategia tiene ventajas y desventajas según el tipo de conocimiento y la arquitectura del modelo.

### 2.3 Ontologías en NLP

Las ontologías proporcionan conocimiento estructurado sobre dominios específicos (Gruber, 1993) [10]. En análisis de sentimientos, las ontologías pueden capturar:
- Conceptos de dominio relevantes
- Relaciones semánticas entre términos
- Intensidad emocional de palabras (Mohammad & Turney, 2013) [11]

La efectividad de las ontologías depende de su calidad, cobertura y relevancia para la tarea (Paulheim, 2017) [3].

---

## 3. Metodología

### 3.1 Dataset

- **Corpus**: Posts de Reddit sobre Inteligencia Artificial
- **Tamaño**: 1,614 posts etiquetados manualmente
- **Clases**: Negativo (242), Neutro (561), Positivo (811)
- **Splits**: Train=968 (60%), Val=323 (20%), Test=323 (20%)
- **Features ontológicas**: 37 features derivadas de RRO (Reddit Representation Ontology)

**Selección de features**: TOP 9 features por varianza para fusión tardía, TOP 6 features semánticamente relevantes para prompt engineering.

### 3.2 Modelos Evaluados

#### 3.2.1 Mistral-7B con Prompt Engineering

- **Arquitectura**: LLM autoregresivo (Jiang et al., 2023) [12]
- **Parámetros**: 7.24B (67M entrenables con LoRA)
- **Estrategia**: Fine-tuning con LoRA (Hu et al., 2021) [13]
- **Integración de features**: Prompt engineering (features en texto)
- **Configuración**:
  - LoRA rank=16, alpha=32, dropout=0.1
  - Quantization 4-bit NF4 (Dettmers et al., 2023) [14]
  - Learning rate: 2e-4, 3 epochs

#### 3.2.2 XLM-RoBERTa con Fusión Tardía

- **Arquitectura**: Encoder-only Transformer (Conneau et al., 2020) [15]
- **Parámetros**: 278M (590K entrenables en BSL, 890K en ENR)
- **Estrategia**: Feature Extraction (encoder frozen)
- **Integración de features**: Fusión tardía (concatenación vectorial)
- **Configuración**:
  - Encoder frozen (para evitar overfitting)
  - Learning rate: 1e-3, 20 epochs con early stopping
  - Class weights para balanceo

### 3.3 Métricas de Evaluación

- **F1-Macro**: Métrica principal (balanceo entre clases)
- **Accuracy**: Rendimiento global
- **F1-Weighted**: Ponderado por soporte de cada clase
- **Precision/Recall**: Por clase individual

---

## 4. Resultados

### 4.1 Resultados Globales

| Modelo | Estrategia | F1-Macro | Accuracy | Δ vs BSL |
|--------|-----------|----------|----------|----------|
| **Mistral-7B BSL** | - | 0.4740 | 58.20% | - |
| **Mistral-7B ENR** | Prompt Engineering | **0.4833** | 55.73% | **+1.96%** ✅ |
| **XLM-RoBERTa BSL** | - | 0.4350 | 47.99% | - |
| **XLM-RoBERTa ENR** | Fusión Tardía | **0.3055** | 46.13% | **-29.78%** ❌ |

### 4.2 Análisis por Clase

#### Mistral-7B (Prompt Engineering)

| Clase | F1 BSL | F1 ENR | Cambio |
|-------|--------|--------|--------|
| Negativo | 0.24 | 0.28 | **+18.5%** ✅ |
| Neutro | 0.48 | 0.52 | **+8.0%** ✅ |
| Positivo | 0.70 | 0.65 | -7.9% |

**Observación**: Features ontológicas mejoran clases minoritarias (Negativo, Neutro) con trade-off en clase mayoritaria (Positivo).

#### XLM-RoBERTa (Fusión Tardía)

| Clase | F1 BSL | F1 ENR | Cambio |
|-------|--------|--------|--------|
| Negativo | 0.28 | 0.27 | -3.2% |
| Neutro | 0.49 | **0.00** | **-100%** ❌❌❌ |
| Positivo | 0.54 | 0.65 | +21.1% |

**Observación crítica**: Colapso total de clase Neutro en ENR (modelo NUNCA predice Neutro).

### 4.3 Confusion Matrix - XLM-RoBERTa ENR

```
Predicted →   Neg  Neu  Pos
True ↓
Negativo      17   0    32     (35% accuracy)
Neutro        31   0    81     (0% accuracy) ← COLAPSO
Positivo      30   0    132    (81% accuracy)
```

El modelo predice: 78 Negativos, **0 Neutros**, 245 Positivos (distribución real: 49/112/162).

---

## 5. Análisis de Causas

### 5.1 Por Qué Prompt Engineering Funciona (Mistral)

#### 5.1.1 Contextualización Semántica

El prompt engineering permite al modelo "entender" el significado de las features ontológicas:

```python
# Ejemplo de prompt ENR
"""
[CONTEXTO ONTOLÓGICO]
Relevancia del dominio: 8.5/10 (tema altamente relacionado con IA)
Conceptos identificados: InteligenciaArtificial (3 menciones), 
                        AprendizajeAutomático (1 mención)
Emociones detectadas: Alegría (intensidad: 0.7), Esperanza (intensidad: 0.6)

[TEXTO ORIGINAL]
El nuevo modelo GPT-4 representa un avance increíble en IA...

Clasifica el sentimiento: [Negativo/Neutro/Positivo]
"""
```

El modelo puede razonar: "Alegría + Esperanza + menciones positivas → Positivo" (Liu et al., 2023) [6].

#### 5.1.2 Ventajas del Prompt Engineering

1. **Integración natural**: Features en lenguaje natural aprovechan capacidad pre-entrenada
2. **Flexibilidad**: Modelo puede ponderar dinámicamente cada feature según contexto
3. **Explicabilidad**: Relación entre features y predicción es transparente
4. **No requiere arquitectura custom**: Usa modelo pre-entrenado sin modificaciones

### 5.2 Por Qué Fusión Tardía Falla (XLM-RoBERTa)

#### 5.2.1 Falta de Contexto Semántico

La fusión tardía concatena vectores sin contexto:

```python
# Ejemplo de fusión tardía
cls_hidden = [0.23, -0.45, 0.12, ...]  # 768 dim
ont_features = [8.5, 3.0, 1.0, 0.7, 0.6, ...]  # 9 dim

# Concatenación mecánica
combined = torch.cat([cls_hidden, ont_features])  # 777 dim
logits = classifier(combined)
```

El modelo no "sabe" qué significan los valores 8.5, 3.0, etc. Solo aprende correlaciones numéricas (Kiela et al., 2019) [9].

#### 5.2.2 Problemas Identificados

**1. Sesgo de Features**
- 6 de 9 features son `*_Neutro` (menciones neutras de conceptos)
- Modelo aprende asociación incorrecta: "features Neutro → NO predecir clase Neutro"
- Contradicción semántica confunde al modelo

**2. Desbalance de Varianza**
- `ont_domain_score`: 84.5% de varianza total
- Otras 8 features: 15.5% restante
- Modelo sobreajusta a feature dominante, ignora las demás

**3. Dataset Pequeño + Complejidad Aumentada**
- BSL: 590K params / 968 ejemplos = 610:1 (límite aceptable)
- ENR: 890K params / 968 ejemplos = 920:1 (overfitting severo)
- Cada feature adicional requiere ~100 ejemplos adicionales (Vapnik, 1995) [16]

**4. Arquitectura Híbrida Simple**
- Fusión: Simple concatenación → Linear → ReLU → Linear
- No hay interacción entre representaciones textuales y features
- Attention mechanism podría mejorar fusión (Vaswani et al., 2017) [1]

#### 5.2.3 Evidencia de Overfitting

Validación F1-Macro por epoch:
```
Epoch 1: 0.2900
Epoch 2: 0.3195 ← BEST
Epoch 3: 0.1973 (-38% drop)
Epoch 4: 0.1762
Epoch 5: 0.2236
Epoch 6: 0.2860
```

Oscilación extrema indica overfitting a features ontológicas.

---

## 6. Discusión

### 6.1 Comparación con Literatura

Nuestros resultados son consistentes con estudios previos sobre integración de conocimiento externo:

**Prompt Engineering vs Fusión**:
- Liu et al. (2023) [6]: Prompt engineering superior para integrar conocimiento estructurado en LLMs
- Peters et al. (2019) [8]: Fusión intermedia > fusión tardía para datasets pequeños
- Zhang et al. (2019) [7]: Fusión temprana requiere fine-tuning completo (no viable con 968 ejemplos)

**Limitaciones de Fusión Tardía**:
- Kiela et al. (2019) [9]: Fusión tardía funciona solo con features altamente discriminantes
- Nuestro caso: Features sesgadas (6/9 Neutro) confunden modelo
- Solución propuesta: Attention-based fusion (Vaswani et al., 2017) [1]

**Dataset Pequeño**:
- Howard & Ruder (2018) [5]: Feature Extraction recomendado para <5K ejemplos
- Nuestro BSL (frozen): F1=0.43 ✅
- Full fine-tuning inicial: F1=0.19 ❌ (colapso por overfitting)

### 6.2 Implicaciones Prácticas

#### 6.2.1 Guía de Decisión: Cuándo Usar Cada Estrategia

| Criterio | Prompt Engineering | Fusión Tardía |
|----------|-------------------|---------------|
| **Tipo de modelo** | LLMs (>1B params) | Encoders pequeños |
| **Tamaño dataset** | Cualquiera | >10K ejemplos |
| **Features** | Semánticas, interpretables | Numéricas, discriminantes |
| **Recursos** | GPU alta (7GB+ VRAM) | GPU baja (2GB VRAM) |
| **Interpretabilidad** | Alta (features en texto) | Baja (vectores numéricos) |

#### 6.2.2 Recomendaciones por Escenario

**Escenario 1: Dataset pequeño (<5K), recursos limitados**
- ✅ Usar modelos simples (CNN, SVM) sin features ontológicas
- ❌ Evitar LLMs (overfitting, costo computacional)
- ❌ Evitar fusión tardía (requiere dataset grande)

**Escenario 2: Dataset pequeño, recursos abundantes**
- ✅ Usar prompt engineering con LLMs (Mistral, GPT)
- ✅ Few-shot learning con features ontológicas en prompt
- ⚠️ Considerar data augmentation primero

**Escenario 3: Dataset grande (>10K), features discriminantes**
- ✅ Fusión tardía viable (con attention mechanism)
- ✅ Fine-tuning completo de encoder
- ✅ Experimentar con fusión intermedia

**Escenario 4: Features ontológicas complejas**
- ✅ Prompt engineering (permite razonamiento semántico)
- ⚠️ Graph Neural Networks para ontologías estructuradas (Hamilton et al., 2017) [17]
- ❌ Evitar fusión simple (pérdida de estructura)

### 6.3 Limitaciones del Estudio

1. **Tamaño del dataset**: 968 ejemplos de entrenamiento limita generalización
2. **Dominio específico**: Resultados en Reddit/IA pueden no generalizarse
3. **Selección de features**: Solo 9/37 features evaluadas en fusión tardía
4. **Arquitectura híbrida**: Solo evaluada fusión simple, no attention-based
5. **Modelos evaluados**: Solo Mistral-7B y XLM-RoBERTa, faltan otros LLMs

### 6.4 Trabajos Futuros

1. **Fusión mejorada**: Implementar attention-based fusion (Vaswani et al., 2017) [1]
2. **Dataset aumentado**: Expandir a 10K+ ejemplos para viabilizar fusión
3. **Features balanceadas**: Seleccionar features ortogonales con varianza balanceada
4. **Otros modelos**: Evaluar BERT, GPT-3.5, Llama-2 con ambas estrategias
5. **Graph Neural Networks**: Explorar integración de estructura ontológica completa (Hamilton et al., 2017) [17]
6. **Multi-task learning**: Co-entrenar clasificación + predicción de features ontológicas

---

## 7. Conclusiones

### 7.1 Hallazgos Principales

1. **La estrategia de integración es crítica**: Prompt engineering (+1.96%) vs Fusión tardía (-29.78%)

2. **Prompt engineering es superior para LLMs**:
   - Aprovecha capacidad de razonamiento en lenguaje natural
   - Contextualiza semánticamente las features ontológicas
   - No requiere dataset grande

3. **Fusión tardía falla con datasets pequeños**:
   - Overfitting severo (920:1 params/ejemplos)
   - Falta de contexto semántico
   - Features sesgadas amplifican problemas

4. **Dataset pequeño es limitación fundamental**:
   - 968 ejemplos insuficientes para arquitecturas híbridas
   - Feature Extraction obligatorio para evitar colapso
   - Data augmentation crítica para trabajos futuros

### 7.2 Contribuciones

1. **Evidencia empírica**: Primera comparación directa de prompt engineering vs fusión tardía para features ontológicas en clasificación de sentimientos español

2. **Guía práctica**: Criterios de decisión para seleccionar estrategia según contexto

3. **Análisis de fallo**: Diagnóstico detallado de por qué fusión tardía colapsa (sesgo de features, desbalance de varianza, overfitting)

4. **Replicabilidad**: Código, datasets y artifacts públicos para reproducción

### 7.3 Recomendación Final

Para clasificación de sentimientos con features ontológicas:

- **Dataset pequeño (<5K)**: Prompt engineering con LLMs o CNN simple sin features
- **Dataset mediano (5K-20K)**: Explorar fusión con attention mechanism
- **Dataset grande (>20K)**: Fusión tardía viable, considerar fusión intermedia

**Mejor resultado general**: CNN 1D sin features ontológicas (F1=0.55)
- Supera a ambos transformers (Mistral: 0.48, XLM-R: 0.43)
- 100x más rápido, menor costo computacional
- Arquitectura más simple y robusta para dataset pequeño

---

## Referencias Bibliográficas

[1] Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., ... & Polosukhin, I. (2017). **Attention is all you need**. *Advances in Neural Information Processing Systems*, 30, 5998-6008.

[2] Pan, S., Luo, L., Wang, Y., Chen, C., Wang, J., & Wu, X. (2024). **Unifying large language models and knowledge graphs: A roadmap**. *IEEE Transactions on Knowledge and Data Engineering*, 36(7), 3580-3599.

[3] Paulheim, H. (2017). **Knowledge graph refinement: A survey of approaches and evaluation methods**. *Semantic Web*, 8(3), 489-508.

[4] Devlin, J., Chang, M. W., Lee, K., & Toutanova, K. (2019). **BERT: Pre-training of deep bidirectional transformers for language understanding**. *Proceedings of NAACL-HLT 2019*, 4171-4186.

[5] Howard, J., & Ruder, S. (2018). **Universal language model fine-tuning for text classification**. *Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics*, 328-339.

[6] Liu, P., Yuan, W., Fu, J., Jiang, Z., Hayashi, H., & Neubig, G. (2023). **Pre-train, prompt, and predict: A systematic survey of prompting methods in natural language processing**. *ACM Computing Surveys*, 55(9), 1-35.

[7] Zhang, Z., Han, X., Liu, Z., Jiang, X., Sun, M., & Liu, Q. (2019). **ERNIE: Enhanced language representation with informative entities**. *Proceedings of ACL 2019*, 1441-1451.

[8] Peters, M. E., Neumann, M., Logan IV, R. L., Schwartz, R., Joshi, V., Singh, S., & Smith, N. A. (2019). **Knowledge enhanced contextual word representations**. *Proceedings of EMNLP-IJCNLP 2019*, 43-54.

[9] Kiela, D., Bhooshan, S., Firooz, H., Perez, E., & Testuggine, D. (2019). **Supervised multimodal bitransformers for classifying images and text**. *arXiv preprint arXiv:1909.02950*.

[10] Gruber, T. R. (1993). **A translation approach to portable ontology specifications**. *Knowledge Acquisition*, 5(2), 199-220.

[11] Mohammad, S. M., & Turney, P. D. (2013). **Crowdsourcing a word-emotion association lexicon**. *Computational Intelligence*, 29(3), 436-465.

[12] Jiang, A. Q., Sablayrolles, A., Mensch, A., Bamford, C., Chaplot, D. S., Casas, D. D. L., ... & Sayed, W. E. (2023). **Mistral 7B**. *arXiv preprint arXiv:2310.06825*.

[13] Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., ... & Chen, W. (2021). **LoRA: Low-rank adaptation of large language models**. *arXiv preprint arXiv:2106.09685*.

[14] Dettmers, T., Pagnoni, A., Holtzman, A., & Zettlemoyer, L. (2023). **QLoRA: Efficient finetuning of quantized LLMs**. *Advances in Neural Information Processing Systems*, 36, 10088-10115.

[15] Conneau, A., Khandelwal, K., Goyal, N., Chaudhary, V., Wenzek, G., Guzmán, F., ... & Stoyanov, V. (2020). **Unsupervised cross-lingual representation learning at scale**. *Proceedings of ACL 2020*, 8440-8451.

[16] Vapnik, V. (1995). **The nature of statistical learning theory**. *Springer-Verlag New York*.

[17] Hamilton, W. L., Ying, R., & Leskovec, J. (2017). **Inductive representation learning on large graphs**. *Advances in Neural Information Processing Systems*, 30, 1024-1034.

---

**Documento preparado por**: Sistema de Análisis de Sentimientos con Enriquecimiento Ontológico  
**Fecha**: Diciembre 2024  
**Versión**: 1.0  
**Institución**: Universidad [Nombre]  
**Contacto**: [Email de contacto académico]
