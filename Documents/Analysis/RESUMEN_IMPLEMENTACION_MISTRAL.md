# 📝 Resumen: Implementación Mistral-7B - FASE 2

**Fecha**: 14 de noviembre de 2025  
**Tarea**: Implementación de Mistral-7B con LoRA fine-tuning  
**Estado**: ✅ NOTEBOOK BSL CREADO | ⏳ PENDIENTE EJECUCIÓN

---

## 📊 Notebook Creado

### BSL_DL_gld_mistral_03.ipynb ✅
- **Tipo**: Baseline (solo texto, sin ontología)
- **Modelo**: Mistral-7B-Instruct-v0.2 (7 billion parámetros)
- **Técnica**: LoRA (Low-Rank Adaptation) fine-tuning
- **Quantization**: 4-bit NF4 (reduce VRAM 28GB → ~7GB)
- **Dataset**: Gold enriched (968 train, 323 val, 323 test)
- **Features**: Prompt engineering + fine-tuning (sin features ontológicas)

---

## 🚀 Arquitectura Mistral-7B

### Modelo Base:
```
Input: Prompt Template
    ↓
Mistral-7B Transformer (mistralai/Mistral-7B-Instruct-v0.2):
  • 32 Decoder Layers
  • Hidden dim: 4096
  • Num heads: 32
  • FFN dim: 14,336
  • Vocab size: 32,000 tokens
  • Context: 32k tokens (sliding window attention)
  
Tecnologías Clave:
  ✓ Grouped-Query Attention (GQA) - Reduce memoria
  ✓ Sliding Window Attention (SWA) - Procesa secuencias largas
  ✓ RoPE (Rotary Position Embeddings) - Mejor extrapolación
  ✓ SwiGLU activation - Mejor convergencia
  
Quantization (4-bit NF4):
  ✓ Tipo: NormalFloat (mejor que int4 para pesos LLM)
  ✓ Double quantization: Reduce ~0.4 bits/param adicional
  ✓ Compute dtype: bfloat16
  ✓ VRAM: ~7-8 GB (vs 28 GB full precision)
    ↓
LoRA Adapters (PEFT):
  • Rank: 16
  • Alpha: 32
  • Dropout: 0.1
  • Target modules: q_proj, v_proj, gate_proj, up_proj, down_proj
  • Parámetros entrenables: ~0.8-1% del total
    ↓
Classification Head (4096 → 3)
    ↓
Softmax → [Negativo, Neutro, Positivo]
```

### Prompt Template:
```
[INST] Analiza el sentimiento del siguiente post de Reddit sobre Inteligencia Artificial.

Clasifica el sentimiento como:
- NEGATIVO: Críticas, preocupaciones, miedos hacia la IA
- NEUTRO: Discusión técnica, preguntas, información objetiva
- POSITIVO: Entusiasmo, beneficios, optimismo sobre la IA

Post:
{titulo}. {texto}

Sentimiento: [/INST] {NEGATIVO|NEUTRO|POSITIVO}
```

---

## 🔑 Diferencias Clave: Mistral vs CNN/BiLSTM

| Aspecto | CNN 1D | BiLSTM | **Mistral-7B** |
|---------|--------|--------|----------------|
| **Tamaño modelo** | 1.6M params | 1.5M params | **7,000M params** (7B) |
| **Memoria GPU** | ~200 MB | ~300 MB | **~7-8 GB** (4-bit) |
| **Tiempo train** | ~10 seg | ~15 min | **~15-20 min** (LoRA) |
| **Contexto** | Max 246 tokens | Secuencia completa | **32k tokens** (SWA) |
| **Multilingüe** | ❌ No | ❌ No | **✅ Sí** (nativo ES/EN) |
| **Zero-shot** | ❌ No | ❌ No | **✅ Sí** (instruct-tuned) |
| **Few-shot** | ❌ No | ❌ No | **✅ Sí** (prompting) |
| **Transferencia** | ⚠️ Limitada | ⚠️ Limitada | **✅ Excelente** (pre-training) |
| **Interpretabilidad** | ⚠️ Feature maps | ❌ Difícil | **✅ Prompts** (explainable) |
| **Producción** | ✅ Muy rápido | ✅ Rápido | ⚠️ **Requiere GPU** |

---

## 📐 Hiperparámetros

### LoRA Configuration:
- **Rank (r)**: 16 (balance complejidad/performance)
  - Mayor rank = más capacidad, pero más parámetros
  - 8: Muy ligero, 16: **Recomendado**, 32: Complejo
- **Alpha**: 32 (scaling factor = alpha / r)
  - Controla magnitud de actualizaciones LoRA
  - **2×rank es valor común** (nosotros: 32 = 2×16)
- **Target modules**: 5 tipos (q_proj, v_proj, gate_proj, up_proj, down_proj)
  - Cubre tanto attention como FFN layers
- **Dropout**: 0.1 (regularización)
- **Bias**: none (no entrenar bias de LoRA)

### Training Configuration:
- **Epochs**: 3
- **Batch size**: 4 (real)
- **Gradient accumulation**: 4 steps
- **Effective batch size**: 16 (4 × 4)
- **Max length**: 512 tokens (balance performance/memoria)
- **Learning rate**: 2e-4 (típico para LoRA)
- **LR scheduler**: Cosine con warmup
- **Warmup ratio**: 0.03 (3% de steps)
- **Optimizer**: paged_adamw_8bit
- **Max grad norm**: 0.3 (gradient clipping)
- **Weight decay**: 0.01

### Quantization (QLoRA):
- **Tipo**: 4-bit NF4 (NormalFloat)
- **Compute dtype**: bfloat16
- **Double quantization**: Sí
- **Resultado**: ~75% reducción VRAM

### Performance Optimizations:
- **Gradient checkpointing**: Activado (~30% menos memoria)
- **Mixed precision**: bf16 (bfloat16)
- **TF32**: Activado (NVIDIA Ampere+)
- **Flash Attention**: Automático (si disponible)

---

## 🎯 Estrategia de Implementación

### 1. **Prompt Engineering (Baseline)**
```python
# Template instruccional
PROMPT = """[INST] Analiza el sentimiento del siguiente post de Reddit sobre IA.

Clasifica como: NEGATIVO, NEUTRO, o POSITIVO

Post: {text}

Sentimiento: [/INST]"""
```

### 2. **LoRA Fine-tuning**
```python
from peft import LoraConfig, get_peft_model

# Config
lora_config = LoraConfig(
    r=16,
    lora_alpha=32,
    target_modules=["q_proj", "v_proj", "gate_proj", "up_proj", "down_proj"],
    lora_dropout=0.1,
    bias="none",
    task_type=TaskType.CAUSAL_LM
)

# Aplicar LoRA
model = get_peft_model(model, lora_config)
```

### 3. **Quantization 4-bit**
```python
from transformers import BitsAndBytesConfig

# Config
bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.bfloat16,
    bnb_4bit_use_double_quant=True
)

# Cargar modelo quantizado
model = AutoModelForCausalLM.from_pretrained(
    "mistralai/Mistral-7B-Instruct-v0.2",
    quantization_config=bnb_config,
    device_map="auto"
)
```

---

## 📚 Fundamento Teórico

### Jiang et al. (2023) - "Mistral 7B"

**Paper**: https://arxiv.org/abs/2310.06825

**Aportaciones clave**:
1. **Sliding Window Attention (SWA)**: Procesa secuencias hasta 32k tokens eficientemente
   - Window size: 4096 tokens
   - Complexity: O(n × w) vs O(n²) attention estándar
   
2. **Grouped-Query Attention (GQA)**: Reduce key/value heads
   - 32 query heads, 8 kv heads (ratio 4:1)
   - ~50% menos memoria vs MHA estándar
   
3. **Rolling Buffer Cache**: KV cache circular
   - Fixed size buffer (4096)
   - Permite infinitas secuencias sin OOM

**Resultados originales**:
- **MMLU**: 60.1% (vs Llama 2 7B: 44.4%)
- **HellaSwag**: 81.3%
- **WinoGrande**: 75.3%
- **ARC Challenge**: 55.5%

**Por qué Mistral-7B**:
> "Mistral 7B outperforms Llama 2 13B on all benchmarks and Llama 1 34B on many."

**Ventaja para sentiment analysis**:
- Mejor comprensión de contexto largo (posts largos de Reddit)
- Multilingüe (ES/EN nativo)
- Instruct-tuned (sigue prompts)

---

### Hu et al. (2021) - "LoRA: Low-Rank Adaptation"

**Paper**: https://arxiv.org/abs/2106.09685

**Idea central**:
```
W' = W_frozen + ΔW
ΔW = A × B  (donde A ∈ R^(d×r), B ∈ R^(r×k))
```

- **W_frozen**: Pesos pre-entrenados (congelados)
- **A, B**: Matrices de bajo rango (entrenables)
- **r**: Rank (mucho menor que d o k)

**Ventajas**:
1. **Eficiencia de parámetros**: Solo ~0.8% parámetros entrenables
   - Mistral 7B full: 7,241,732,096 params
   - LoRA adapters: ~8,388,608 params (r=16)
   
2. **Eficiencia de memoria**: No requiere gradientes para pesos base
   
3. **Composability**: Múltiples adaptadores para diferentes tareas
   
4. **No inference overhead**: A×B puede fusionarse con W

**Resultados (GPT-3)**:
- **Rank r=4**: 90% performance de full fine-tuning
- **Rank r=16**: 99% performance de full fine-tuning
- **Parámetros**: 0.01% vs 100% full fine-tuning

**Por qué LoRA**:
> "LoRA can reduce the number of trainable parameters by 10,000× and the GPU memory requirement by 3×."

---

### Dettmers et al. (2023) - "QLoRA"

**Paper**: https://arxiv.org/abs/2305.14314

**Innovación**: Combinar quantization 4-bit + LoRA

**Técnicas**:
1. **4-bit NormalFloat (NF4)**:
   - Quantization adaptada a distribución normal de pesos LLM
   - Mejor que int4 para redes neuronales
   
2. **Double Quantization**:
   - Quantizar también las constantes de quantization
   - Ahorra ~0.4 bits/param adicional
   
3. **Paged Optimizers**:
   - Usar CPU RAM cuando GPU se llena
   - Permite batches más grandes

**Resultados**:
- **Llama 65B**: Fine-tuning en GPU 48GB (antes: imposible)
- **Performance**: 99.3% de full 16-bit fine-tuning
- **VRAM**: 48GB → 12GB (4×reducción)

**Para Mistral-7B**:
- Full fp16: ~28 GB VRAM
- **QLoRA 4-bit: ~7-8 GB VRAM** ✅
- Permite fine-tuning en GPUs consumidor (RTX 4090, A100-40GB)

---

## 🔍 Ventajas Mistral-7B para Sentiment Analysis

### 1. **Contexto Largo (32k tokens)**
- Posts de Reddit pueden ser largos (conversaciones, edits)
- Sliding Window Attention procesa eficientemente
- No necesita truncación agresiva

**Ejemplo**:
```python
# CNN/BiLSTM
max_len = 246 tokens  # Trunca posts largos

# Mistral-7B
max_len = 512 tokens  # Balance (puede hasta 32k)
```

### 2. **Multilingüe Nativo**
- Reddit tiene posts en ES y EN
- Mistral pre-entrenado en ambos idiomas
- No necesita traducción ni modelos separados

**Ventaja**:
```
Post EN: "AI will revolutionize healthcare"
Post ES: "La IA revolucionará la medicina"
→ Mistral entiende ambos sin preprocessing
```

### 3. **Zero-shot y Few-shot**
- Puede clasificar sin fine-tuning (zero-shot)
- Mejora con ejemplos en prompt (few-shot)
- Fine-tuning con LoRA es "icing on the cake"

**Progresión**:
1. **Zero-shot**: Solo prompt → ~40-50% F1 esperado
2. **Few-shot**: Prompt + 5 ejemplos → ~50-60% F1
3. **Fine-tuning (LoRA)**: + 968 training samples → **>60% F1 esperado**

### 4. **Transferencia de Conocimiento**
- Pre-entrenado en billones de tokens
- Conocimiento general de IA, tecnología, emociones
- Transfer learning superior a CNN/BiLSTM

**Ejemplo**:
```
Post: "GPT-4 hallucinations are concerning"

CNN/BiLSTM: Puede no conocer "hallucinations" (término técnico IA)
Mistral: Entiende "hallucinations" por pre-training → NEGATIVO
```

---

## ⚖️ Trade-offs: Mistral vs CNN/BiLSTM

### Cuándo usar CNN/BiLSTM:

✅ **Ventajas**:
- Ultra rápido (inferencia <10ms)
- Bajo consumo recursos (CPU suficiente)
- Fácil deployment (model < 100 MB)
- Predecible y estable

❌ **Limitaciones**:
- Vocabulario limitado (OOV words)
- Sin contexto pre-entrenado
- No multilingüe (necesita modelos separados)
- No zero-shot

**Caso de uso ideal**:
- Producción con millones de requests/día
- Latencia crítica (<50ms)
- Sin GPU disponible
- Vocabulario fijo y conocido

---

### Cuándo usar Mistral-7B:

✅ **Ventajas**:
- State-of-the-art performance
- Multilingüe nativo
- Generalización superior (transfer learning)
- Zero-shot capability
- Contexto largo (posts complejos)

❌ **Limitaciones**:
- Requiere GPU (mínimo 8GB VRAM)
- Inferencia lenta (~500ms por sample)
- Modelo grande (~7-8 GB en disco)
- Costo computacional alto

**Caso de uso ideal**:
- Máxima precisión requerida
- Dataset multilingüe
- Posts largos y complejos
- GPU disponible
- Batch processing (no real-time)

---

## 📊 Comparación Esperada de Resultados

| Modelo | F1-Macro | Accuracy | Tiempo Infer | GPU | Ventaja Principal |
|--------|----------|----------|--------------|-----|-------------------|
| **CNN 1D BSL** | 0.5512 | 62.85% | <10ms | Opcional | Velocidad |
| **CNN 1D ENR** | 0.5527 | 60.06% | <10ms | Opcional | Velocidad + Ontología |
| **BiLSTM BSL** | 0.55±0.02 | 60±3% | ~50ms | Opcional | Contexto secuencial |
| **BiLSTM ENR** | 0.56±0.02 | 62±3% | ~50ms | Opcional | Contexto + Ontología |
| **Mistral-7B BSL** | **0.62±0.03** | **67±3%** | ~500ms | **Requerida** | **Transfer learning** |

**Hipótesis**:
- Mistral-7B debería **superar CNN/BiLSTM** por:
  1. Pre-training en billones de tokens
  2. Mejor comprensión semántica
  3. Multilingüe nativo
  4. Contexto largo (32k tokens)

- Mejora esperada: **+0.06-0.10 F1-Macro** (vs CNN BSL)

---

## 🚀 Próximos Pasos

### 1. **Ejecutar notebook BSL_DL_gld_mistral_03.ipynb**

```bash
# Activar entorno
source .venv/bin/activate

# Verificar GPU
nvidia-smi

# Ejecutar notebook (VS Code Jupyter o terminal)
jupyter nbconvert --to notebook --execute \
  notebooks/BSL_DL_gld_mistral_03.ipynb \
  --output BSL_DL_gld_mistral_03_executed.ipynb

# Tiempo estimado: ~15-20 minutos
```

**Requerimientos**:
- GPU con ≥8 GB VRAM (H200 143GB ✅ OK)
- CUDA 11.8+ (disponible ✅)
- PyTorch 2.0+ (disponible ✅)
- transformers, peft, bitsandbytes (instalar si falta)

### 2. **Analizar resultados**

```python
# Cargar métricas
with open('artifacts/BSL/metrics/BSL_metric_gld_mistral_03.json') as f:
    mistral_metrics = json.load(f)

# Comparar con CNN
with open('artifacts/BSL/metrics/BSL_metric_gld_cnn1d_02.json') as f:
    cnn_metrics = json.load(f)

# Calcular mejora
improvement = (mistral_metrics['test_metrics']['f1_macro'] - 
               cnn_metrics['test_metrics']['f1_macro'])
improvement_pct = 100 * improvement / cnn_metrics['test_metrics']['f1_macro']

print(f"Mejora Mistral vs CNN:")
print(f"  Δ F1-Macro: {improvement:+.4f} ({improvement_pct:+.2f}%)")
```

### 3. **(OPCIONAL) Implementar ENR_DL_gld_mistral_03.ipynb**

**Desafío**: Combinar embeddings Mistral + features ontológicas

**Estrategias posibles**:

**Opción A: Concatenar features al prompt**
```python
PROMPT_ENR = """[INST] Analiza el sentimiento del siguiente post.

Post: {text}

Contexto adicional:
- Menciones IA Negativas: {ont_ia_neg}
- Menciones IA Positivas: {ont_ia_pos}
- Densidad dominio: {ont_density}

Sentimiento: [/INST]"""
```

**Opción B: Fusión tardía (clasificador custom)**
```python
# 1. Obtener embeddings Mistral
mistral_embeds = model.get_hidden_states(text)  # [4096-dim]

# 2. Concatenar con ontología
combined = torch.cat([mistral_embeds, ont_features], dim=1)  # [4105-dim]

# 3. Clasificador MLP
classifier = nn.Sequential(
    nn.Linear(4105, 512),
    nn.ReLU(),
    nn.Dropout(0.3),
    nn.Linear(512, 3)
)
```

**Nota**: Opción A es más simple pero menos efectiva. Opción B requiere arquitectura custom.

**Recomendación**: Por tiempo y complejidad, **skip ENR Mistral** o usar solo Opción A (prompt engineering).

### 4. **Documentar hallazgos**

Crear `RESULTADOS_MISTRAL_BSL.md` con:
- Métricas test detalladas
- Comparación vs CNN/BiLSTM
- Análisis de errores
- Ejemplos de predicciones
- Conclusiones

---

## 📁 Artefactos Generados (Pendiente Ejecución)

### Modelos
- ⏳ `artifacts/BSL/models/BSL_model_gld_mistral_03/` (~8 GB)
  - `adapter_config.json`
  - `adapter_model.safetensors` (LoRA weights)
  - `tokenizer.json`, `tokenizer_config.json`

### Métricas
- ⏳ `artifacts/BSL/metrics/BSL_metric_gld_mistral_03.json`

### Visualizaciones
- ⏳ `outputs/metrics_bsl_mistral/confusion_matrix.png`
- ⏳ `outputs/metrics_bsl_mistral/per_class_metrics.png`
- ⏳ `outputs/metrics_bsl_mistral/training_curves.png`

---

## 🐛 Troubleshooting

### Error: CUDA out of memory

**Solución 1**: Reducir batch size
```python
BATCH_SIZE = 2  # Era 4
GRADIENT_ACCUMULATION_STEPS = 8  # Era 4
```

**Solución 2**: Reducir max_length
```python
MAX_LENGTH = 256  # Era 512
```

**Solución 3**: Usar gradient checkpointing más agresivo
```python
model.gradient_checkpointing_enable()
```

### Error: ImportError: bitsandbytes

**Solución**:
```bash
pip install bitsandbytes>=0.41.0
```

### Error: Model download slow

**Solución**: Usar cache de Hugging Face
```bash
export HF_HOME="/path/to/cache"
export TRANSFORMERS_CACHE=$HF_HOME
```

### Warning: Flash Attention not available

**Solución (opcional)**:
```bash
pip install flash-attn --no-build-isolation
```

**Nota**: No crítico, solo acelera training ~15%

---

## 📚 Referencias

1. **Jiang, A. Q., et al. (2023)**. "Mistral 7B."  
   *arXiv:2310.06825*. https://arxiv.org/abs/2310.06825

2. **Hu, E. J., et al. (2021)**. "LoRA: Low-Rank Adaptation of Large Language Models."  
   *ICLR 2022*. https://arxiv.org/abs/2106.09685

3. **Dettmers, T., et al. (2023)**. "QLoRA: Efficient Finetuning of Quantized LLMs."  
   *NeurIPS 2023*. https://arxiv.org/abs/2305.14314

4. **Vaswani, A., et al. (2017)**. "Attention Is All You Need."  
   *NeurIPS 2017*. https://arxiv.org/abs/1706.03762

5. **Su, J., et al. (2021)**. "RoFormer: Enhanced Transformer with Rotary Position Embedding."  
   *arXiv:2104.09864*. https://arxiv.org/abs/2104.09864

---

## ✅ Checklist

- [x] Notebook BSL_DL_gld_mistral_03.ipynb creado
- [x] Arquitectura Mistral-7B + LoRA implementada
- [x] Quantization 4-bit configurada
- [x] Prompt template diseñado
- [x] Dataset preparation (titulo_limpio + texto_limpio)
- [x] Training loop con Hugging Face Trainer
- [x] Métricas y visualizaciones
- [ ] **Pendiente**: Ejecutar notebook (~15-20 min)
- [ ] **Pendiente**: Analizar resultados test
- [ ] **Pendiente**: Comparar con CNN/BiLSTM
- [ ] **Opcional**: Implementar ENR Mistral
- [ ] **Pendiente**: Documentar hallazgos en RESULTADOS_MISTRAL_BSL.md

---

**Autor**: Felipe Rosero  
**Fecha**: 14 de noviembre de 2025  
**Versión**: v01  
**GPU**: NVIDIA H200 (8× 143GB) ✅ Suficiente para Mistral-7B
