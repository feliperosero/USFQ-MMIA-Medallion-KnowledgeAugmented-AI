# 📋 Dataset de Etiquetas para Análisis de Sentimiento

Este directorio contiene los archivos de etiquetas (ground truth) para entrenamiento y evaluación de modelos de análisis de sentimiento.

## 📁 Archivos

### `BSL_gold_labels_manual_v02.parquet`

**Versión actual y recomendada** - Dataset de etiquetas optimizado con re-etiquetado inteligente.

#### Características:
- **Registros**: 1,614 posts etiquetados
- **Método**: Híbrido (validación humana + reglas NLP)
- **Fecha de actualización**: 2025-11-10
- **Tamaño**: ~0.84 MB
- **Columnas**: 16 (optimizado de 69)

#### Distribución de clases:
```
neg (negativo):  242 registros (15.0%)
neu (neutral):   561 registros (34.8%)
pos (positivo):  811 registros (50.2%)
```

#### Mejoras vs v01:
- ✅ **22.1x menos desbalanceado** (de 85% vs 3% a 50% vs 15%)
- ✅ **Confianza mejorada**: 75.5% → 85.4% (+9.9%)
- ✅ **Columnas reducidas**: 69 → 16 (76.8% reducción)
- ✅ **Tamaño optimizado**: 1.7 MB → 0.84 MB (50.6% reducción)

#### Estructura de columnas:

| Columna | Tipo | Descripción |
|---------|------|-------------|
| `id` | string | Identificador único del post (Reddit ID) |
| `subreddit_nombre` | category | Nombre del subreddit origen |
| `fecha_creacion_utc` | datetime64 | Fecha de creación del post (UTC) |
| `titulo` | string | Título original del post |
| `texto` | string | Texto original del post |
| `texto_model` | string | Texto procesado para el modelo (limpio, lowercase) |
| **`label`** | **int8** | **Etiqueta numérica: 0=neg, 1=neu, 2=pos** |
| **`sentimiento_label`** | **category** | **Etiqueta textual: 'neg', 'neu', 'pos'** |
| **`p_neg`** | **float64** | **Probabilidad de sentimiento negativo [0-1]** |
| **`p_neu`** | **float64** | **Probabilidad de sentimiento neutral [0-1]** |
| **`p_pos`** | **float64** | **Probabilidad de sentimiento positivo [0-1]** |
| `idioma_detectado` | category | Idioma detectado automáticamente |
| `longitud_texto` | int64 | Longitud del texto en caracteres |
| `_version` | string | Versión del dataset (2.0) |
| `_fecha_actualizacion` | string | Timestamp de última actualización |
| `_metodo_etiquetado` | string | Método usado para etiquetar |

## 🔄 Historial de versiones

### v02 (actual) - 2025-11-10
- Re-etiquetado inteligente con reglas NLP avanzadas
- Optimización de columnas (reducción de 69 a 16)
- Mejora significativa del balance de clases
- Incremento de confianza promedio
- Tipos de datos optimizados (categorical, int8)
- Métadataadicionada para trazabilidad

### v01 (legacy) - 2024-09-18
- Versión original con 1,614 registros
- Fuertemente desbalanceado hacia clase positiva
- 69 columnas con información redundante
- Ubicación: `data/silver/BSL_data_gld_labels_v01.parquet` (deprecado)

## 🎯 Uso recomendado

### Cargar dataset:
```python
import pandas as pd

# Cargar etiquetas
df_labels = pd.read_parquet('data/labels/BSL_gold_labels_manual_v02.parquet')

# Extraer variables
X_text = df_labels['texto_model']
y = df_labels['label']  # 0, 1, 2

# Probabilidades (opcional, para análisis)
probs = df_labels[['p_neg', 'p_neu', 'p_pos']]
```

### Split train/validation/test:
```python
from sklearn.model_selection import train_test_split

# Estratificado por label
X_train, X_temp, y_train, y_temp = train_test_split(
    X_text, y, test_size=0.3, stratify=y, random_state=42
)

X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.5, stratify=y_temp, random_state=42
)
```

### Manejar desbalance:
```python
from sklearn.linear_model import LogisticRegression
from sklearn.utils.class_weight import compute_class_weight

# Calcular pesos automáticamente
class_weights = compute_class_weight(
    class_weight='balanced',
    classes=np.unique(y_train),
    y=y_train
)
class_weight_dict = dict(zip(np.unique(y_train), class_weights))

# Entrenar con pesos
model = LogisticRegression(class_weight=class_weight_dict)
model.fit(X_train_features, y_train)
```

## 📊 Análisis de calidad

### Criterios de etiquetado (v02):

**Negativo (neg):**
- Violaciones de seguridad (breach, hack, leak)
- Problemas legales (lawsuit, sued, banned)
- Fracasos técnicos (crash, failure, broken)
- Crisis y controversias (scandal, disaster)
- Pérdidas financieras (layoff, shutdown, decline)

**Neutral (neu):**
- Noticias factuales sin juicio de valor
- Anuncios corporativos (deal, partnership, agreement)
- Publicaciones de investigación (study, research, data)
- Preguntas informativas
- Actualizaciones técnicas (update, version, release)

**Positivo (pos):**
- Innovaciones y avances (breakthrough, revolutionary)
- Éxitos y logros (success, achievement, growth)
- Aprobaciones y lanzamientos (approved, launched)
- Reconocimientos (award, praised, celebrated)
- Mejoras y progresos (improvement, advance, better)

### Validación:
- Confianza mínima: 40% (30 registros de baja confianza revisados)
- Confianza promedio: 85.4%
- Confianza alta (>70%): 92.6% de registros
- Método: Híbrido (reglas NLP + validación de etiquetas originales con alta confianza)

## ⚠️ Importante

1. **NO actualizar automáticamente**: Este es un ground truth validado. Cualquier cambio debe ser documentado.

2. **Usar siempre `class_weight='balanced'`**: Aunque v02 está más balanceado que v01, sigue habiendo diferencias (50% vs 15%).

3. **Evaluar con métricas balanceadas**: Usar F1-macro, no solo accuracy.

4. **Validación cruzada estratificada**: Siempre usar `stratify=y` en splits para mantener proporciones.

## 🔗 Referencias

- Notebooks que usan este dataset:
  - `notebooks/BSL_ML_gld_tfidf_lr_01.ipynb` (Baseline TF-IDF + LogReg)
  - `notebooks/ENR_ML_gld_tfidf_lr_01.ipynb` (Enriquecido con ontología)
  - `notebooks/BSL_DL_gld_xlm_roberta_01.ipynb` (Deep Learning)

- Artifacts generados:
  - `artifacts/BSL/configs/BSL_config_gld_label_map_v01.json` (mapeo de labels)
  - `artifacts/BSL/configs/BSL_config_gld_class_weights_v01.json` (pesos de clases)

## 📝 Notas

- El dataset cubre 5 subreddits principales: artificial, technology, politics, worldnews, business
- Idioma: Principalmente inglés (detectado automáticamente)
- Período: Posts de 2025-07 a 2025-11
- Longitud promedio: ~350 caracteres por post
