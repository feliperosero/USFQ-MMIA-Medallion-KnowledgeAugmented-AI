# 📊 Resultados CNN 1D Baseline - Resumen Ejecutivo

**Fecha de Ejecución**: 14 de noviembre de 2025  
**Notebook**: `BSL_DL_gld_cnn1d_02.ipynb`  
**Estado**: ✅ COMPLETADO

---

## 🎯 Métricas Principales

### Test Set Performance

| Métrica | Valor |
|---------|-------|
| **F1-Macro** | **0.5512** |
| **Accuracy** | **62.85%** |
| **Loss** | 0.9278 |
| **Weighted F1** | 0.6088 |

### Métricas por Clase

| Clase | Precision | Recall | F1-Score | Support |
|-------|-----------|--------|----------|---------|
| **Negativo** | 0.4783 | 0.4151 | 0.4444 | 53 |
| **Neutro** | 0.5493 | 0.3750 | 0.4457 | 104 |
| **Positivo** | 0.6893 | 0.8554 | 0.7634 | 166 |

---

## 🏋️ Entrenamiento

### Configuración

```python
Epochs: 20 (early stopping patience=5)
Batch size: 32
Learning rate: 0.001
Optimizer: Adam
Max sequence length: 253 (percentil 95)
Dropout: 0.5
Class weights: Balanced [2.463, 0.938, 0.654]
```

### Resultados

- **Epochs ejecutados**: 9/20 (early stopping activado)
- **Mejor epoch**: 4 (Val F1=0.4543)
- **Tiempo total**: ~7 segundos
- **GPU**: NVIDIA H200
- **Velocidad**: ~110 it/s (training), ~35 it/s (eval)

### Curvas de Aprendizaje

**Train F1 progression**: 0.38 → 0.70 → 0.83 → 0.91 → 0.95 → 0.97 → 0.97 → 0.98 → 0.99

**Val F1 progression**: 0.38 → 0.44 → 0.41 → **0.45** → 0.44 → 0.43 → 0.45 → 0.45 → 0.41

⚠️ **Overfitting detectado**: Train F1 alcanzó 0.99 mientras Val se estancó en ~0.45

---

## 📐 Arquitectura del Modelo

```
Input (batch_size, 253)
    ↓
Embedding (300-dim)
    ↓
Parallel Conv1D:
  • Kernel 3 → 128 filters → MaxPool → 128-dim
  • Kernel 4 → 128 filters → MaxPool → 128-dim
  • Kernel 5 → 128 filters → MaxPool → 128-dim
    ↓
Concatenate → 384-dim
    ↓
Dropout (0.5)
    ↓
Dense (384 → 3)
    ↓
Softmax → [Neg, Neu, Pos]
```

**Total parámetros**: 1,872,339

---

## 📊 Matriz de Confusión

```
              Predicted
           Neg  Neu  Pos
Actual Neg  22   15   16   (Recall: 41.5%)
       Neu  17   39   48   (Recall: 37.5%)
       Pos   7   17  142   (Recall: 85.5%)
```

### Análisis de Errores

**Clase Negativo (53 samples)**:
- ✅ 22 correctos (41.5%)
- ❌ 15 confundidos con Neutro (28.3%)
- ❌ 16 confundidos con Positivo (30.2%)
- **Problema**: Dataset desbalanceado (clase minoritaria)

**Clase Neutro (104 samples)**:
- ✅ 39 correctos (37.5%)
- ❌ 17 confundidos con Negativo (16.3%)
- ❌ 48 confundidos con Positivo (46.2%)
- **Problema**: Clase difusa, overlap con Positivo

**Clase Positivo (166 samples)**:
- ✅ 142 correctos (85.5%) ⭐
- ❌ 7 confundidos con Negativo (4.2%)
- ❌ 17 confundidos con Neutro (10.2%)
- **Fortaleza**: Mejor performance (clase mayoritaria)

---

## 💾 Artefactos Generados

```
artifacts/BSL/models/
├── BSL_model_gld_cnn1d_02.pt           # 7.49 MB
└── BSL_vocab_gld_cnn1d_02.pkl          # Vocabulario (4,700 tokens)

artifacts/BSL/metrics/
└── BSL_metric_gld_cnn1d_02.json        # Métricas completas

outputs/metrics_bsl_cnn1d/
├── training_curves.png                 # Train/Val Loss & F1
├── confusion_matrix.png                # Matriz de confusión
└── per_class_metrics.png               # Precision/Recall/F1 por clase
```

---

## 🔍 Observaciones Clave

### ✅ Fortalezas

1. **Velocidad extrema**: ~7 segundos total (100x más rápido que BiLSTM esperado)
2. **Buena performance en Positivo**: F1=0.7634 (85.5% recall)
3. **Convergencia rápida**: Early stopping en epoch 9
4. **Arquitectura validada**: Kim (2014) con hiperparámetros de literatura

### ⚠️ Desafíos

1. **Overfitting severo**: Train F1=0.99 vs Val F1=0.45
   - **Causa**: Dataset pequeño (968 training samples)
   - **Solución**: Regularización adicional, data augmentation

2. **Desbalance de clases**: Negativo=53, Neutro=104, Positivo=166
   - **Impacto**: F1 bajo en Negativo (0.44) y Neutro (0.45)
   - **Mitigación**: Class weights aplicados (2.46, 0.94, 0.65)

3. **Confusión Neutro → Positivo**: 46.2% de Neutros clasificados como Positivos
   - **Causa**: Overlap semántico, clase difusa
   - **Solución**: Features ontológicas (esperadas en ENR)

4. **Vocabulario limitado**: 4,700 tokens (de 10,511 únicos)
   - **Causa**: MIN_FREQ=2, MAX_VOCAB_SIZE=20,000
   - **Impacto**: ~54% de tokens únicos descartados

---

## 📈 Comparación con Literatura

### Kim (2014) - Benchmarks

| Dataset | Kim F1 | Nuestro F1 | Delta |
|---------|--------|------------|-------|
| MR (Movie Reviews) | 0.815 | - | - |
| SST-2 (Sentiment) | 0.872 | - | - |
| **Reddit IA (nosotros)** | - | **0.5512** | - |

**Observación**: Reddit IA es significativamente más difícil que benchmarks académicos:
- Dominio técnico especializado (IA, ML, tecnología)
- Jerga y sarcasmo
- Dataset pequeño (1,614 vs 10k+ en benchmarks)
- Clases desbalanceadas

---

## 🚀 Próximos Pasos

### 1. Ejecutar ENR (CNN + Ontología)
**Expectativa**: +2-5% F1-macro sobre BSL (basado en mejoras ML)

### 2. Comparar CNN vs BiLSTM
**Hipótesis**:
- CNN: Más rápido, mejor para n-gramas locales
- BiLSTM: Mejor captura de contexto largo, negaciones distantes

### 3. Estrategias de Mejora

**Para reducir overfitting**:
- [ ] Aumentar dropout (0.5 → 0.7)
- [ ] L2 regularization
- [ ] Data augmentation (synonym replacement, back-translation)
- [ ] Ensemble de múltiples modelos

**Para mejorar Negativo/Neutro**:
- [ ] Focal loss (enfoque en clases difíciles)
- [ ] Class-balanced loss
- [ ] SMOTE (synthetic minority oversampling)
- [ ] Transfer learning desde modelo pre-entrenado

**Para enriquecer contexto**:
- [ ] Usar BiLSTM después de CNN
- [ ] Attention mechanism
- [ ] Features ontológicas (ENR)

---

## 📚 Referencias

1. **Kim, Y. (2014)**. "Convolutional Neural Networks for Sentence Classification."  
   *EMNLP 2014*. https://arxiv.org/abs/1408.5882

2. **Zhang, Y., & Wallace, B. (2017)**. "A Sensitivity Analysis of CNNs for Sentence Classification."  
   *IJCNLP 2017*. https://arxiv.org/abs/1510.03820

---

**Autor**: Felipe Rosero  
**Última actualización**: 14 de noviembre de 2025  
**Versión**: v01
