# ⚠️ Análisis: ENR BiLSTM Peor que BSL

**Fecha**: 2025-01-15  
**Problema**: ENR BiLSTM+Ontología (F1=0.4887) está -9.2% PEOR que BSL BiLSTM (F1=0.5383)

---

## 📊 Resultados Comparativos

### BSL BiLSTM (Solo Texto)
- **Test F1-macro**: 0.5383
- **Test Accuracy**: 0.5882
- **Mejor época**: 14/15
- **Vocabulario**: 4,817 tokens
- **Parámetros**: 1,918,703
- **Dataset**: silver.parquet (text_combined)

### ENR BiLSTM (Texto + 37 Features Ontológicas)
- **Test F1-macro**: 0.4887
- **Test Accuracy**: 0.5666
- **Mejor época**: 7/15
- **Vocabulario**: 5,002 tokens
- **Parámetros**: 1,978,939
- **Dataset**: gold_enriched_ontology.parquet (text_combined)
- **Features**: 37 ontología + texto

### Diferencia
- **ΔF1-macro**: -0.0496 (-9.2%)
- **ΔAccuracy**: -0.0216 (-3.7%)

---

## 🔍 Hipótesis de Por Qué ENR es Peor

### 1. **Overfitting Más Severo**
**BSL**:
- Train F1: 0.9975 (época 14)
- Val F1: 0.5036 (época 14)
- Brecha: ~0.49

**ENR**:
- Train F1: 1.0000 (época 7+)
- Val F1: 0.5161 (época 7)
- Brecha: ~0.48

**Problema**: Ambos modelos tienen overfitting severo, pero ENR alcanza F1=1.0 en training MÁS RÁPIDO (época 7 vs 14), sugiriendo que memoriza más rápidamente pero generaliza peor.

### 2. **Dataset Diferente**
**BSL**: silver.parquet
- 35,855 posts originales
- Filtrado a 1,614 posts con label
- Text coverage: 100% (titulo_limpio + texto_limpio)

**ENR**: gold_enriched_ontology.parquet
- 1,614 posts (subset de silver)
- Text coverage: 100% (titulo_limpio + texto_limpio)
- **DIFERENCIA**: Tiene 37 features ontológicas adicionales

**¿Son los mismos posts?**: Probablemente sí, pero necesita verificación.

### 3. **Features Ontológicas No Ayudan**

**Posible explicación**:
- Las 37 features ontológicas tienen **92.26% coverage** (1,489/1,614 posts)
- **7.74% de posts SIN ontología** (125 posts)
- Para esos 125 posts, las features ontológicas son 0 (ruido)
- La arquitectura concatena BiLSTM output (256) + ontología (37) → 293 dim
- Si ontología no aporta información útil, solo añade ruido/complejidad

**Features ontológicas**:
```
Domain (10): ont_politics, ont_technology, ont_health, ont_climate, 
             ont_economy, ont_education, ont_ethics, ont_innovation, 
             ont_society, ont_science

Emotion (4): ont_optimism, ont_concern, ont_mixed_feelings, ont_enthusiasm

Modifier (3): ont_cautious, ont_critical, ont_speculative

Metrics (20): ont_readability, ont_subjectivity, ont_lexical_richness, etc.
```

**Problema potencial**: Las features son **frecuencias brutas (sin normalizar)**, rango [0, 48]. Esto puede causar:
- Dominancia de valores grandes
- Gradientes inestables
- Aprendizaje sesgado

### 4. **Vocabulario Diferente**
- **BSL**: 4,817 tokens (min_freq=2, max_vocab=5000)
- **ENR**: 5,002 tokens (min_freq=2, max_vocab=5000)

**¿Por qué diferencia?**: Los datasets son diferentes (silver vs gold). Silver tiene más posts (35K) antes del filtro, por lo que el vocabulario puede ser distinto.

### 5. **Arquitectura Subóptima**
**Actual**:
```
Texto → Embedding(300) → BiLSTM(128×2=256) ┐
                                            ├→ Concat(256+37) → Dense(128→3)
Ontología (37 features) ────────────────────┘
```

**Problemas**:
1. **Concatenación directa**: No hay transformación de las features ontológicas antes de concatenar
2. **Sin normalización**: Las features ontológicas están en rango [0, 48], mientras que BiLSTM output está normalizado por activaciones
3. **Desbalance dimensional**: 256 (BiLSTM) vs 37 (ontología) → BiLSTM domina
4. **No hay attention**: No hay mecanismo para que el modelo aprenda qué features ontológicas son útiles

**Arquitecturas alternativas**:
```python
# Opción A: Normalizar + MLP para ontología
text → BiLSTM(256) ┐
                   ├→ Concat → Dense
ont → Normalize → MLP(37→64) ┘

# Opción B: Attention sobre ontología
text → BiLSTM(256) ┐
                   ├→ Attention → Dense
ont → MLP(37→64) ──┘

# Opción C: Gating mechanism
text → BiLSTM(256) → gate(ont_features) → Dense
```

---

## 🧪 Experimentos Propuestos

### 1. Verificar Dataset Alignment
```python
# Verificar que gold y silver tienen los mismos posts
df_silver = pd.read_parquet('silver.parquet')
df_gold = pd.read_parquet('gold_enriched_ontology.parquet')

# Comparar IDs o hashes
print(f"Silver (filtrado): {len(df_silver[df_silver['label'].notna()])}")
print(f"Gold: {len(df_gold)}")

# Verificar que los textos son idénticos
```

### 2. Normalizar Features Ontológicas
```python
from sklearn.preprocessing import StandardScaler

# Normalizar features ontológicas
scaler = StandardScaler()
ont_features_scaled = scaler.fit_transform(df_train[ont_cols])
```

### 3. Probar Arquitectura con MLP para Ontología
```python
class BiLSTM_Ontology_V2(nn.Module):
    def __init__(self, ...):
        # ...
        self.ont_mlp = nn.Sequential(
            nn.Linear(ont_dim, 64),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(64, 64)
        )
        self.fc = nn.Linear(256 + 64, num_classes)
```

### 4. Analizar Features Ontológicas Útiles
```python
# Correlación entre features ontológicas y labels
from scipy.stats import f_oneway

for col in ont_cols:
    groups = [df_train[df_train['label'] == i][col] for i in range(3)]
    f_stat, p_value = f_oneway(*groups)
    print(f"{col}: F={f_stat:.2f}, p={p_value:.4f}")
```

---

## ✅ Siguientes Pasos

1. **Verificar dataset alignment** (silver vs gold)
2. **Normalizar features ontológicas** (StandardScaler o MinMaxScaler)
3. **Probar arquitectura mejorada** (MLP para ontología)
4. **Analizar feature importance** (qué features ontológicas realmente ayudan)
5. **Reducir overfitting**:
   - Aumentar dropout
   - Regularización L2 más agresiva
   - Early stopping más temprano
   - Data augmentation

---

## 📝 Notas

- **FASE 1 (ML)** mostró que ENR mejora BSL en +46% (LR: 0.3075 → 0.4501)
- **FASE 2 (BiLSTM)** muestra que ENR empeora BSL en -9%
- **Contraste**: En ML, TF-IDF captura features léxicas que se complementan bien con ontología. En DL, BiLSTM ya captura features semánticas, y ontología puede ser redundante o ruidosa.

**Posible conclusión**: Las features ontológicas ayudan más a modelos simples (LR, RF, XGB) que a modelos profundos (BiLSTM). Los modelos profundos pueden aprender representaciones similares desde el texto raw, haciendo las features manuales menos útiles.

---

**Estado**: 🔴 REQUIERE INVESTIGACIÓN Y CORRECCIÓN
