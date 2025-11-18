# Resultados: Mistral-7B Baseline (BSL_DL_gld_mistral_03)

**Fecha:** 14 de Noviembre, 2025  
**Notebook:** `BSL_DL_gld_mistral_03.ipynb`  
**Modelo:** Mistral-7B-Instruct-v0.2 con LoRA  
**Dataset:** gold_enriched_ontology.parquet (968/323/323 train/val/test)

---

## 📊 Resultados Finales (Test Set)

| Métrica | Valor |
|---------|-------|
| **Accuracy** | 58.20% |
| **F1-Macro** | **0.4740** |
| **F1-Weighted** | 0.5551 |
| **Precision-Macro** | 0.6049 |
| **Recall-Macro** | 0.4706 |

### Métricas por Clase

| Clase | Precision | Recall | F1-Score | Support |
|-------|-----------|--------|----------|---------|
| **Negativo** | 0.70 | 0.14 | 0.2373 | 49 |
| **Neutro** | 0.48 | 0.49 | 0.4846 | 112 |
| **Positivo** | 0.64 | 0.78 | **0.7000** | 162 |

### Confusion Matrix

```
         Pred Neg  Pred Neu  Pred Pos
True Neg    [  7      27       15 ]
True Neu    [  0      55       57 ]
True Pos    [  3      33      126 ]
```

**Análisis de Confusion Matrix:**
- Negativo: Alta confusión con Neutro (27/49 = 55.1%)
- Neutro: Confusión balanceada entre Neutro y Positivo
- Positivo: Bien clasificado (126/162 = 77.8% recall)

---

## 🏗️ Arquitectura y Configuración

### Modelo Base
- **Modelo:** mistralai/Mistral-7B-Instruct-v0.2
- **Parámetros totales:** 7.24B
- **Quantization:** 4-bit NF4 (reduce VRAM de ~28GB a ~7GB)
- **Compute dtype:** bfloat16

### LoRA Configuration
```python
{
    "r": 16,                    # LoRA rank
    "lora_alpha": 32,           # Scaling factor: 2.0
    "target_modules": [
        "q_proj", "v_proj",
        "gate_proj", "up_proj", "down_proj"
    ],
    "lora_dropout": 0.1,
    "bias": "none",
    "task_type": "CAUSAL_LM"
}
```

**Parámetros entrenables:**
- LoRA adapters: 67,358,720 (0.93% del total)
- Modelo base: Congelado

### Training Configuration
```python
{
    "num_epochs": 3,
    "batch_size": 4,
    "gradient_accumulation": 4,    # Batch efectivo: 16
    "learning_rate": 2e-4,
    "optimizer": "paged_adamw_8bit",
    "lr_scheduler": "cosine",
    "warmup_ratio": 0.03,
    "max_length": 512,
    "gradient_checkpointing": True,
    "bf16": True
}
```

### Prompt Template
```
[INST] Analiza el sentimiento del siguiente post de Reddit sobre Inteligencia Artificial.

Post:
{text_combined}

Clasifica el sentimiento como NEGATIVO, NEUTRO, o POSITIVO.

Sentimiento: [/INST] {label}
```

**Estrategia de texto:** `text_combined = titulo_limpio + texto_limpio` (100% cobertura)

---

## 🐛 Bug Crítico Encontrado y Corregido

### Problema Original
El Dataset implementado incorrectamente retornaba labels como tensor escalar separado:
```python
# ❌ INCORRECTO
labels = input_ids.clone()
labels[attention_mask == 0] = -100
```

**Síntoma:** Modelo NUNCA predecía clase POSITIVO (F1=0.0000)  
**Causa raíz:** Para Causal Language Models en clasificación, el modelo debe aprender a generar SOLO el label, no todo el prompt. El dataset original entrenaba en TODO el texto.

### Solución Implementada
Implementar **loss masking** correcto separando instrucción (no entrenar) de respuesta (entrenar):

```python
class MistralSentimentDataset(Dataset):
    def __getitem__(self, idx):
        prompt = self.prompts.iloc[idx]
        
        # Separar instrucción de respuesta
        parts = prompt.split('[/INST]')
        instruction = parts[0] + '[/INST]'  # Prompt (no entrenar)
        response = parts[1].strip()          # Label (SÍ entrenar)
        
        # Tokenizar por separado
        instruction_tokens = tokenizer(instruction, ...)
        response_tokens = tokenizer(' ' + response, add_special_tokens=False, ...)
        
        # Combinar
        input_ids = instruction_tokens['input_ids'] + response_tokens['input_ids']
        
        # Labels: -100 para instrucción (ignorado por loss), tokens reales para respuesta
        labels = [-100] * len(instruction_tokens['input_ids']) + response_tokens['input_ids']
        
        # Padding con -100
        ...
        
        return {
            'input_ids': torch.tensor(input_ids),
            'attention_mask': torch.tensor(attention_mask),
            'labels': torch.tensor(labels)
        }
```

**Verificación:**
- Tokens entrenables (labels != -100): ~5 tokens (solo el label: NEGATIVO/NEUTRO/POSITIVO)
- Tokens enmascarados (labels == -100): ~507 tokens (todo el prompt)

### Resultados Antes vs Después de Corrección

| Métrica | Antes (Bug) | Después (Corregido) | Mejora |
|---------|-------------|---------------------|--------|
| **F1-Macro** | 0.2683 | **0.4740** | **+77%** |
| Accuracy | 33.75% | 58.20% | +72% |
| **Positivo F1** | **0.0000** | **0.7000** | ∞ |
| Negativo F1 | 0.3103 | 0.2373 | -24% |
| Neutro F1 | 0.4946 | 0.4846 | -2% |

**Conclusión:** La corrección permitió que el modelo aprendiera correctamente a predecir las 3 clases.

---

## ⏱️ Tiempos de Ejecución

| Etapa | Tiempo |
|-------|--------|
| Carga del modelo | ~2 min |
| Training (3 epochs) | **6.2 min** (370 seg) |
| Evaluación (test) | ~2.2 min (130 seg) |
| **Total** | **~10.4 min** |

**Hardware:** NVIDIA H200 (143GB VRAM)  
**VRAM utilizado:** ~7.2 GB

### Training Loss Evolution
```
Epoch 1: train_loss=0.2884, val_loss=0.2531
Epoch 2: train_loss=0.1900, val_loss=0.2304
Epoch 3: train_loss=0.1242, val_loss=0.2641
Final:   train_loss=0.2049
```

**Observación:** Leve overfitting en epoch 3 (val_loss aumenta a 0.2641)

---

## 📈 Comparación con Otros Modelos

### vs. CNN1D Baseline
| Métrica | CNN1D BSL | Mistral BSL | Diferencia |
|---------|-----------|-------------|------------|
| **F1-Macro** | **0.5512** | 0.4740 | **-14%** ⚠️ |
| Accuracy | 62.85% | 58.20% | -7.4% |
| Training time | ~10 seg | ~6.2 min | **37x más lento** |
| VRAM | ~2 GB | ~7 GB | 3.5x más |

**Conclusión:** CNN1D supera a Mistral-7B en este dataset.

### vs. BiLSTM Baseline
| Métrica | BiLSTM BSL | Mistral BSL | Diferencia |
|---------|------------|-------------|------------|
| **F1-Macro** | ~0.55 | 0.4740 | -14% |
| Training time | ~15 seg | ~6.2 min | 25x más lento |

---

## 💡 Hallazgos Clave

### ✅ Fortalezas
1. **Clase Positivo:** Excelente performance (F1=0.7000, Recall=0.78)
2. **Precision Negativo:** Alta precision (0.70) cuando predice negativo
3. **Fine-tuning eficiente:** LoRA permite entrenar solo 0.93% de parámetros
4. **VRAM eficiente:** 4-bit quantization reduce uso de memoria

### ❌ Debilidades
1. **Clase Negativo:** Muy bajo recall (0.14) - solo detecta 7/49 casos
2. **Confusión Negativo→Neutro:** 55% de negativos clasificados como neutros
3. **Dataset pequeño:** 968 samples de train es insuficiente para LLMs
4. **Overfitting:** Val loss aumenta en epoch 3
5. **Tiempo de entrenamiento:** 37x más lento que CNN sin mejor performance

### 🔍 Análisis por Clase

**Negativo (F1=0.2373):**
- Alta precision (0.70) pero muy bajo recall (0.14)
- Problema: Modelo es conservador, solo predice negativo cuando está muy seguro
- Hipótesis: Pocos ejemplos negativos en train (242/968 = 25%)

**Neutro (F1=0.4846):**
- Performance balanceado (Precision=0.48, Recall=0.49)
- Clase más difícil de distinguir (frontera difusa con otras clases)

**Positivo (F1=0.7000):**
- Mejor clase predicha
- Mayoría en dataset (811/1614 = 50.2%)
- Modelo tiene suficientes ejemplos para aprender bien

---

## 🎯 Recomendaciones

### Para Mejorar Mistral en este Dataset

1. **Aumentar datos de entrenamiento:**
   - 968 samples es muy poco para LLMs
   - Considerar data augmentation o usar dataset silver
   - Target: >5000 samples para fine-tuning efectivo

2. **Balancear clases:**
   - Usar class weights o oversampling para Negativo
   - Actualmente: Neg=25%, Neu=35%, Pos=50%

3. **Prompt engineering:**
   - Incluir ejemplos (few-shot learning)
   - Agregar contexto más específico
   - Experimentar con diferentes templates

4. **Hyperparámetros:**
   - Reducir learning rate (evitar overfitting)
   - Agregar early stopping en epoch 2
   - Experimentar con LoRA rank más alto (r=32 o r=64)

5. **Estrategia alternativa:**
   - Usar Mistral para generación de datos sintéticos
   - Ensemble con CNN (combinar predicciones)

### Decisión sobre Uso en Producción

**NO RECOMENDADO** usar Mistral-7B para este caso de uso porque:
- ❌ Menor F1 que CNN (0.4740 vs 0.5512)
- ❌ 37x más lento
- ❌ Mayor consumo de recursos (7GB vs 2GB VRAM)
- ❌ Dataset demasiado pequeño para LLMs

**RECOMENDADO** usar CNN1D o BiLSTM que tienen:
- ✅ Mejor performance
- ✅ Entrenamiento más rápido
- ✅ Menor uso de recursos
- ✅ Más apropiados para datasets pequeños

---

## 📁 Artifacts Generados

```
artifacts/BSL/
├── models/
│   └── BSL_model_gld_mistral_03/
│       ├── adapter_config.json
│       ├── adapter_model.safetensors
│       └── tokenizer files
└── metrics/
    └── BSL_metric_gld_mistral_03.json

outputs/metrics_bsl_mistral/
├── confusion_matrix.png
├── per_class_metrics.png
└── training_curves.png
```

---

## 📚 Referencias

- **Modelo:** https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- **LoRA Paper:** https://arxiv.org/abs/2106.09685
- **Notebook:** `notebooks/BSL_DL_gld_mistral_03.ipynb`
- **Dataset:** `data/gold/gold_enriched_ontology.parquet`

---

**Última actualización:** 14 de Noviembre, 2025
