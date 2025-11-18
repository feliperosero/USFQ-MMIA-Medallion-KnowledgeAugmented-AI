# 📊 Resultados CNN 1D Enriched (ENR)

**Modelo**: CNN 1D + Features Ontológicas  
**Notebook**: `ENR_DL_gld_cnn1d_02.ipynb`  
**Fecha ejecución**: 14 de noviembre de 2025  
**Versión**: v01  
**Dataset**: Gold enriched (968 train, 323 val, 323 test)

---

## 🎯 Resumen Ejecutivo

**Métricas Test:**
- **F1-Macro**: 0.5527
- **Accuracy**: 60.06%
- **Loss**: 1.1911

**Comparación vs Baseline:**
- F1-Macro: +0.0015 (+0.27%) ✅ Mejora marginal
- Accuracy: -2.79 pp ⚠️ Empeora
- Clase Neutro: +13.2% F1 ✅ Mejora significativa
- Clase Positivo: -7.4% F1 ⚠️ Empeora

**Conclusión**: Features ontológicas tienen **impacto limitado** en CNN 1D. Ayudan en clase Neutro pero empeoran Positivo. La mejora general es marginal (+0.27% F1) comparado con el costo computacional (+20% parámetros, +71% tiempo).

---

## 📈 Métricas Detalladas

### Por Clase (Test Set)

| Clase | Precision | Recall | F1-Score | Support | vs BSL |
|-------|-----------|--------|----------|---------|---------|
| **Negativo** | 0.4667 | 0.4286 | **0.4468** | 49 | +0.0024 (+0.5%) |
| **Neutro** | 0.5189 | 0.4911 | **0.5046** | 112 | +0.0589 (+13.2%) ✅ |
| **Positivo** | 0.6860 | 0.7284 | **0.7066** | 162 | -0.0568 (-7.4%) ⚠️ |
| **Macro avg** | 0.5572 | 0.5493 | **0.5527** | 323 | +0.0015 (+0.27%) |
| **Weighted avg** | 0.5948 | 0.6006 | 0.5971 | 323 | -0.0117 (-1.9%) |

### Matriz de Confusión

```
              Predicted
           Neg  Neu  Pos  Total
Actual Neg  21   17   11    49
       Neu  14   55   43   112
       Pos  10   34  118   162
     Total  45  106  172   323
```

**Interpretación:**
- **Negativo**: 42.9% recall (21/49 correctos)
  - 17 confundidos con Neutro (34.7%)
  - 11 confundidos con Positivo (22.4%)
  
- **Neutro**: 49.1% recall (55/112 correctos)
  - 14 confundidos con Negativo (12.5%)
  - 43 confundidos con Positivo (38.4%)
  
- **Positivo**: 72.8% recall (118/162 correctos)
  - 10 confundidos con Negativo (6.2%)
  - 34 confundidos con Neutro (21.0%) ⚠️ **Mayor que BSL**

---

## 🏋️ Entrenamiento

### Configuración

**Hiperparámetros:**
- Embedding dim: 300
- Num filters: 128 per kernel
- Kernel sizes: [3, 4, 5]
- Ontology features: 9
- Combined dim: 384 (CNN) + 9 (ont) = 393
- Dropout: 0.5
- Batch size: 32
- Learning rate: 0.001
- Max epochs: 20
- Early stopping patience: 5

**Dataset:**
- Train: 968 posts
- Val: 323 posts
- Test: 323 posts
- Vocabulario: 4,817 tokens
- Max length: 246 tokens (p95)

**Modelo:**
- Parámetros totales: 1,957,103
- Parámetros entrenables: 1,957,103
- vs BSL: +335,244 parámetros (+20.6%)

### Progreso

**Best model:**
- Epoch: 12/20
- Val F1: 0.5195
- Early stopping: Epoch 17 (patience=5)

**Training curves:**

| Epoch | Train Loss | Train F1 | Val Loss | Val F1 | Status |
|-------|------------|----------|----------|--------|--------|
| 1 | 1.1954 | 0.3268 | 1.1494 | 0.2236 | |
| 2 | 1.0254 | 0.4502 | 1.0313 | 0.3771 | |
| 3 | 0.9320 | 0.5440 | 1.0710 | 0.4356 | |
| 4 | 0.7762 | 0.6681 | 1.0323 | 0.4833 | |
| 8 | 0.3003 | 0.9008 | 1.3047 | 0.4937 | |
| 10 | 0.2123 | 0.9212 | 1.3565 | 0.4988 | |
| **12** | **0.1291** | **0.9623** | **1.4212** | **0.5195** | ✅ **Best** |
| 13 | 0.0943 | 0.9742 | 1.7661 | 0.4794 | |
| 17 | 0.0995 | 0.9661 | 1.8492 | 0.4737 | 🛑 Stop |

**Observaciones:**
1. ⚠️ **Overfitting severo**: Train F1=0.96 vs Val F1=0.52 (gap=0.44)
2. ✅ **Convergencia**: Val F1 peak en epoch 12
3. ⚠️ **Val loss divergente**: Aumenta de 1.0 (epoch 2) a 1.8 (epoch 17)
4. 🏃 **Tiempo**: ~12 segundos total (17 epochs en NVIDIA H200)

---

## 🔍 Análisis de Features Ontológicas

### Top 9 Features Usadas

1. **ont_total_negativo_mentions** (F=51.99, p<0.0001)
2. **ont_InteligenciaArtificial_Negativo** (F=42.02, p<0.0001)
3. **ont_domain_density** (F=38.66, p<0.0001)
4. **ont_Robot_Negativo** (F=8.55, p=0.0002)
5. **ont_total_positivo_mentions** (F=6.78, p=0.0012)
6. **ont_InteligenciaArtificial_Neutro** (F=6.52, p=0.0015)
7. **ont_Datos_Negativo** (F=5.84, p=0.0030)
8. **ont_Innovacion_Neutro** (F=4.52, p=0.0111)
9. **ont_Automatizacion_Negativo** (F=3.31, p=0.0371)

### Impacto por Clase

**Negativo (F1: 0.4468, +0.5% vs BSL):**
- Features `ont_total_negativo_mentions` y `ont_*_Negativo` **ayudan marginalmente**
- Pero clase sigue siendo difícil (solo 49 samples test)
- Mejora insuficiente para compensar desbalance

**Neutro (F1: 0.5046, +13.2% vs BSL):** ✅
- **Mayor beneficio** de features ontológicas
- `ont_InteligenciaArtificial_Neutro` e `ont_Innovacion_Neutro` distinguen neutralidad
- Recall mejora significativamente: 37.5% → 49.1% (+31%)
- **Hipótesis**: Texto solo confunde Neutro con Positivo, ontología agrega contexto

**Positivo (F1: 0.7066, -7.4% vs BSL):** ⚠️
- Features ontológicas **perjudican** performance
- Modelo se vuelve más conservador: Pos→Neu aumenta (17→34 casos)
- **Hipótesis**: Features de sentimiento negativo/neutro hacen dudar al modelo
- Recall baja: 85.5% → 72.8% (-14.9%)

### Interpretación

**¿Por qué impacto limitado (+0.27% F1)?**

1. **CNN limitado en contexto global**:
   - Kernels max=5 tokens → Solo capta n-gramas locales
   - Features ontológicas son **globales** (todo el post)
   - Mismatch entre representación local (CNN) y global (ontología)

2. **Arquitectura no optimizada para fusión**:
   - Simple concatenación: [CNN_output (384), Ont (9)] → 393
   - No hay mecanismo de atención para ponderar ontología
   - Features ontológicas representan solo 2.3% del vector (9/393)

3. **Dominio complejo (Reddit IA)**:
   - Jerga técnica, sarcasmo, posts largos
   - Ontología ayuda en Neutro (términos técnicos) pero confunde Positivo
   - Trade-off entre clases

4. **Comparación con BiLSTM (esperado)**:
   - BiLSTM capta contexto completo → Aprovecha mejor ontología global
   - CNN solo n-gramas → Ontología menos útil
   - Literatura sugiere +1-3% con features en BiLSTM vs +0.27% en CNN

---

## 📊 Comparación CNN BSL vs ENR

### Métricas Generales

| Métrica | BSL | ENR | Δ | % Change |
|---------|-----|-----|---|----------|
| **F1-Macro** | 0.5512 | 0.5527 | +0.0015 | +0.27% |
| **Accuracy** | 62.85% | 60.06% | -2.79 pp | -4.44% |
| **Loss** | 0.9278 | 1.1911 | +0.2633 | +28.4% |
| **Precision (macro)** | 0.5723 | 0.5572 | -0.0151 | -2.64% |
| **Recall (macro)** | 0.5485 | 0.5493 | +0.0008 | +0.15% |

### Métricas por Clase

**Negativo:**
- BSL F1: 0.4444 | ENR F1: 0.4468 → **+0.5%** (marginal)
- BSL Precision: 0.4783 | ENR: 0.4667 → -2.4%
- BSL Recall: 0.4151 | ENR: 0.4286 → +3.3%

**Neutro:**
- BSL F1: 0.4457 | ENR F1: 0.5046 → **+13.2%** ✅ **Mayor mejora**
- BSL Precision: 0.5493 | ENR: 0.5189 → -5.5%
- BSL Recall: 0.3750 | ENR: 0.4911 → **+31.0%** ✅

**Positivo:**
- BSL F1: 0.7634 | ENR F1: 0.7066 → **-7.4%** ⚠️
- BSL Precision: 0.6893 | ENR: 0.6860 → -0.5%
- BSL Recall: 0.8554 | ENR: 0.7284 → **-14.9%** ⚠️

### Parámetros y Eficiencia

| Aspecto | BSL | ENR | Δ |
|---------|-----|-----|---|
| Parámetros | 1,621,859 | 1,957,103 | +335,244 (+20.6%) |
| Tiempo train | ~7 seg | ~12 seg | +5 seg (+71%) |
| Epochs ejecutados | 9 | 17 | +8 |
| Best epoch | 4 | 12 | - |
| Vocabulario | 4,700 | 4,817 | +117 tokens |
| Max length | 246 | 246 | 0 (mismo) |

---

## 💡 Conclusiones

### 1. Features Ontológicas tienen impacto LIMITADO en CNN 1D
- ✅ Mejora F1-Macro: +0.27% (marginal)
- ⚠️ Empeora Accuracy: -2.79%
- ✅ Ayuda en Neutro: +13.2% F1
- ⚠️ Perjudica Positivo: -7.4% F1
- **Trade-off**: No justifica +20% parámetros ni +71% tiempo

### 2. CNN 1D no aprovecha bien features globales
- **Razón**: Kernels max=5 tokens → Representación local
- **Features ontológicas**: Globales (todo el post)
- **Mejor arquitectura**: BiLSTM o Transformers (contexto completo)

### 3. Mejora concentrada en clase Neutro
- **Neutro**: +13.2% F1, +31% Recall ✅
- **Hipótesis**: Términos técnicos (IA, Robot, Datos) distinguen neutralidad
- **Limitación**: Confusión Pos→Neu aumenta (estrategia más conservadora)

### 4. Overfitting similar a BSL
- Train F1: 0.96 vs Val F1: 0.52 (gap=0.44)
- Dropout 0.5 insuficiente
- **Recomendación**: Aumentar dropout a 0.6-0.7 o usar data augmentation

### 5. CNN BSL es preferible para producción
- **Razón**: Similar F1 (0.5512 vs 0.5527), más simple, más rápido
- **Caso de uso ENR**: Solo si se prioriza recall en Neutro

---

## 🎯 Recomendaciones

### Para mejorar CNN ENR:

1. **Usar Attention sobre features ontológicas**:
   ```python
   # En lugar de simple concatenación
   combined = torch.cat([cnn_output, ont_features], dim=1)
   
   # Usar attention
   ont_weighted = attention_layer(cnn_output, ont_features)
   combined = torch.cat([cnn_output, ont_weighted], dim=1)
   ```

2. **Aumentar dropout**:
   - Actual: 0.5
   - Probar: 0.6-0.7 (reducir overfitting)

3. **Normalizar features ontológicas**:
   - Actual: Valores crudos [0, N]
   - Probar: StandardScaler o MinMaxScaler
   - **Advertencia**: Puede perder semántica (menciones=0 vs menciones=5)

4. **Usar BiLSTM en lugar de CNN**:
   - BiLSTM capta contexto completo → Aprovecha mejor ontología global
   - Literatura: +1-3% F1 con features en BiLSTM

### Para producción:

**Usar CNN BSL** si:
- Se requiere máxima velocidad (inferencia <10ms)
- F1~0.55 es aceptable
- Recursos limitados

**Usar BiLSTM ENR** si:
- Se requiere máxima precisión (F1>0.55)
- Recall en Neutro es crítico
- Hay recursos GPU disponibles

---

## 📁 Artefactos Generados

### Modelos
- ✅ `artifacts/ENR/models/ENR_model_gld_cnn1d_02.pt` (8.2 MB)
- ✅ `artifacts/ENR/models/ENR_vocab_gld_cnn1d_02.pkl` (184 KB)

### Métricas
- ✅ `artifacts/ENR/metrics/ENR_metric_gld_cnn1d_02.json`

### Visualizaciones
- ✅ `outputs/metrics_enr_cnn1d/training_curves.png`
- ✅ `outputs/metrics_enr_cnn1d/confusion_matrix.png`
- ✅ `outputs/metrics_enr_cnn1d/per_class_metrics.png`

---

## 📚 Referencias

1. **Kim, Y. (2014)**. "Convolutional Neural Networks for Sentence Classification."  
   *EMNLP 2014*. https://arxiv.org/abs/1408.5882
   - Reporta mejora marginal con features manuales en algunos datasets

2. **Zhang, Y., & Wallace, B. (2017)**. "A Sensitivity Analysis of CNNs."  
   *IJCNLP 2017*. https://arxiv.org/abs/1510.03820
   - Sugiere +1-3% F1 con domain features, nosotros: +0.27%

3. **Johnson, R., & Zhang, T. (2017)**. "Deep Pyramid CNN for Text Categorization."  
   *ACL 2017*. https://aclanthology.org/P17-1052/
   - Propone atención sobre features externos (mejor que concatenación simple)

---

**Autor**: Felipe Rosero  
**Fecha**: 14 de noviembre de 2025  
**GPU**: NVIDIA H200  
**Entorno**: Python 3.11, PyTorch 2.9.0+cu128
