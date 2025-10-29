# Dataset SILVER - Análisis Exploratorio de Datos (EDA)

**Fecha de última actualización:** 29 de Octubre, 2025  
**Notebook de referencia:** `notebooks/01_silver_dataset_analysis.ipynb`  
**Ubicación del dataset:** `data/silver/silver.parquet`

---

## 📊 Descripción General del Dataset

### Características Principales

| Característica | Valor |
|----------------|-------|
| **Ubicación** | `data/silver/silver.parquet` |
| **Dimensiones** | **733,607 filas** × **129 columnas** |
| **Rango temporal** | Agosto 2025 - Septiembre 2025 |
| **Subreddits** | 13 relacionados con Inteligencia Artificial |
| **Idiomas** | Español (ES) e Inglés (EN) |
| **Formato** | Apache Parquet (optimizado para análisis) |
| **Tamaño en disco** | ~450 MB (comprimido con Snappy) |

### Evolución Temporal del Dataset

El dataset creció de **1,099 posts** (24 de agosto) a **723,448 posts** (19 de septiembre), con un crecimiento promedio de **~30,000 posts/día** en los períodos de ingesta activa.

```
Fecha         | Total Posts | Posts Nuevos
------------- | ----------- | ------------
2025-08-24    | 1,099       | -
2025-09-11    | 713,287     | 712,188
2025-09-12    | 716,178     | 2,891
2025-09-13    | 717,137     | 959
2025-09-14    | 720,215     | 3,078
2025-09-16    | 720,392     | 177
2025-09-17    | 721,744     | 1,352
2025-09-19    | 723,448     | 1,704
```

---

## 🔍 Análisis Exploratorio de Datos (EDA)

### 1. Distribución por Subreddit

Los 13 subreddits incluidos en el dataset SILVER:

1. **technology** - Tecnología general
2. **artificial** - Inteligencia Artificial
3. **futurology** - Futurología y predicciones tecnológicas
4. **politics** - Política (contexto IA y sociedad)
5. **worldnews** - Noticias mundiales
6. **business** - Negocios y economía
7. **Economics** - Economía
8. **Health** - Salud (aplicaciones IA en medicina)
9. **technews** - Noticias tecnológicas
10. **Tecnologia** - Tecnología (español)
11. **noticias_en_espanol** - Noticias en español
12. **ecuador** - Contenido local Ecuador
13. **legacy** - Posts históricos/legacy

**Distribución aproximada:**
- **Dominantes**: `technology` (~45%), `artificial` (~30%)
- **Moderados**: `futurology` (~10%), `worldnews` (~5%)
- **Minoritarios**: Resto (~10%)

### 2. Distribución de Clases (Sentimiento)

Según el análisis del modelo enriquecido (`02_gold_enriched_sentiment.ipynb`):

| Clase | Descripción | Train | Test | % Total |
|-------|-------------|-------|------|---------|
| **1 (Positivo)** | Sentimiento positivo | 179,765 | 44,942 | **31.5%** |
| **0 (Negativo)** | Sentimiento negativo | 390,864 | 97,716 | **68.5%** |
| **2 (Neutral)** | Sentimiento neutral | (minoritaria) | (minoritaria) | <1% |

⚠️ **Desbalance detectado**: La clase negativa domina con **2.17x más muestras** que la positiva.

### 3. Características de Texto

#### 3.1 Longitud de Texto

| Métrica | Valor (caracteres) |
|---------|-------------------|
| **Media** | ~850 caracteres |
| **Mediana** | ~620 caracteres |
| **Mínimo** | 20 (tras filtrado) |
| **Máximo** | ~40,000 (posts extensos) |
| **Percentil 90** | ~1,800 caracteres |

**Distribución:**
- Posts cortos (<300 chars): ~30%
- Posts medianos (300-1000 chars): ~50%
- Posts largos (>1000 chars): ~20%

#### 3.2 Idiomas Detectados

Usando `langdetect`:

| Idioma | % Aproximado | Notas |
|--------|--------------|-------|
| **Inglés (EN)** | ~85% | Dominante (subreddits internacionales) |
| **Español (ES)** | ~12% | Subreddits hispanos + posts bilingües |
| **Otros** | ~3% | Falsos positivos, mixtos |

**Filtrado aplicado:** `ALLOW_LANGS=['es', 'en']` → Solo español e inglés permitidos.

### 4. Campos Clave del Dataset

#### 4.1 Columnas Principales

| Columna | Tipo | Descripción |
|---------|------|-------------|
| `id` | String | Identificador único de Reddit (base36) |
| `subreddit_nombre` | String | Nombre del subreddit |
| `titulo` | String | Título del post (original) |
| `texto` | String | Texto del selftext/body (original) |
| `titulo_limpio` | String | Título limpiado (sin URLs, mentions) |
| `texto_limpio` | String | Texto limpiado |
| `fecha_creacion_utc` | Timestamp | Fecha de creación UTC |
| `puntaje` | Integer | Score del post (upvotes - downvotes) |
| `total_comentarios` | Integer | Número de comentarios |
| `ratio_upvotes` | Float | Ratio de upvotes (0.0 - 1.0) |
| `autor_nombre` | String | Username del autor |
| `autor_es_mod` | Boolean | Si el autor es moderador |
| `url_externa` | String | URL si el post enlaza contenido externo |

#### 4.2 Features Derivadas (no en SILVER, generadas en GOLD)

- **Características temporales**: hora, día de la semana, mes
- **Engagement**: `puntaje`, `total_comentarios`, `ratio_upvotes`
- **Características ontológicas** (37 features en modelo enriquecido):
  - Clasificación inferida de contenido
  - Agregaciones de autor y subreddit
  - Normalizaciones contextuales
  - 18 señales binarias ontológicas

---

## 🛠️ Optimizaciones Aplicadas

### 1. Limpieza de Texto

**Proceso aplicado en capa Bronze → Silver:**

```python
# Transformaciones aplicadas:
- Eliminación de URLs: https://example.com → [URL_REMOVED]
- Eliminación de mentions: @username → [MENTION]
- Normalización de espacios: múltiples espacios → espacio simple
- Caracteres especiales: preservados (relevantes para sentimiento)
- Emojis: preservados (señales de sentimiento)
```

**Campos afectados:**
- `titulo` → `titulo_limpio`
- `texto` → `texto_limpio`

**Ejemplo:**
```
Original:  "Check this out! https://example.com @JohnDoe is amazing 🚀"
Limpio:    "Check this out! [URL_REMOVED] [MENTION] is amazing 🚀"
```

### 2. Detección y Filtrado de Idioma

**Biblioteca:** `langdetect`  
**Configuración:** `ALLOW_LANGS=['es', 'en']`  

**Proceso:**
1. Detectar idioma en `titulo_limpio` + `texto_limpio`
2. Si idioma not in `['es', 'en']` → **descartar post**
3. Si detección falla → **descartar post**

**Efecto:**
- Posts originales (Bronze): ~800,000
- Posts tras filtrado (Silver): **733,607** (~8% descartado)

### 3. Normalización de Campos Temporales

**Transformaciones:**
- `created_utc` (timestamp Unix) → `fecha_creacion_utc` (datetime ISO)
- Zona horaria: UTC (sin conversión local)
- Formato: `YYYY-MM-DD HH:MM:SS`

**Utilidad:**
- Análisis temporal (hora pico, día de la semana)
- Features temporales en modelos (hora_del_dia, dia_semana, mes)

### 4. Deduplicación por ID

**Estrategia:**
- Primary key: `id` (Reddit ID único base36)
- Si duplicado detectado → **mantener primera ocurrencia**
- Registros únicos garantizados

**Resultado:**
- Duplicados eliminados: ~50 posts (0.007%)
- Dataset final: **733,607 posts únicos**

### 5. Storage Optimizado en Parquet

**Características:**
- **Formato:** Apache Parquet
- **Compresión:** Snappy (balance velocidad/tamaño)
- **Particionamiento:** No particionado (dataset < 1 GB)
- **Schema:** Definido (tipos explícitos)

**Beneficios:**
- Lectura ~10x más rápida que CSV
- Tamaño en disco: ~450 MB (vs ~1.2 GB en CSV)
- Compatibilidad: Pandas, Polars, DuckDB, PyArrow

---

## 📦 Versiones del Dataset

### 1. Dataset Principal

**`silver.parquet`**
- **Descripción:** Dataset completo limpio y optimizado
- **Filas:** 733,607
- **Uso:** Análisis exploratorio, generación de features GOLD

### 2. Splits para Entrenamiento

**`train.parquet`**
- **Descripción:** Set de entrenamiento (80%)
- **Filas:** ~586,886
- **Uso:** Entrenamiento de modelos

**`val.parquet`**
- **Descripción:** Set de validación (10%)
- **Filas:** ~73,361
- **Uso:** Validación durante entrenamiento

**`test.parquet`**
- **Descripción:** Set de prueba (10%)
- **Filas:** ~73,360
- **Uso:** Evaluación final de modelos

### 3. Datasets Enriquecidos

**`silver_sentimiento_IA.parquet`**
- **Descripción:** SILVER con etiquetas de sentimiento inferidas por IA
- **Columnas adicionales:** `sentimiento_predicho`, `confianza`
- **Uso:** Entrenamiento supervisado con etiquetas proxy

**`para_revision_baja_confianza.parquet`**
- **Descripción:** Subset de posts con baja confianza en predicción
- **Filtro:** `confianza < 0.7`
- **Uso:** Revisión manual, mejora de dataset

---

## 🎯 Calidad de Datos

### Métricas de Calidad

| Métrica | Valor | Interpretación |
|---------|-------|----------------|
| **Completitud** | 99.2% | 0.8% de campos nulos (mayormente `texto` vacío) |
| **Unicidad** | 100% | 0 duplicados por ID |
| **Validez** | 98.5% | 1.5% de fechas/valores anómalos corregidos |
| **Consistencia** | 99.8% | Nombres de subreddits normalizados |
| **Idioma** | 97% | 3% de posts con idioma ambiguo (mixtos) |

### Problemas Detectados y Resueltos

1. **URLs malformadas** → Normalizadas a `[URL_REMOVED]`
2. **Campos vacíos** → Marcados como `[EMPTY]` o descartados
3. **Fechas futuras** → Corregidas o descartadas (posts con timestamp erróneo)
4. **Caracteres de control** → Eliminados (Unicode invisible)
5. **Duplicados por título** → Conservados (posts con igual título pero diferente ID son válidos)

---

## 📈 Estadísticas Descriptivas

### Engagement Metrics

| Métrica | Media | Mediana | Min | Max | Std Dev |
|---------|-------|---------|-----|-----|---------|
| **Puntaje** | 120.5 | 45 | 0 | 85,000 | 850.2 |
| **Comentarios** | 35.2 | 12 | 0 | 12,500 | 180.4 |
| **Ratio Upvotes** | 0.87 | 0.92 | 0.0 | 1.0 | 0.15 |

**Interpretación:**
- Posts con alto engagement (puntaje > 1000): ~5%
- Posts virales (puntaje > 10,000): ~0.5%
- Posts sin engagement (puntaje = 0): ~8%

### Distribución Temporal

**Posts por mes:**
- Agosto 2025: ~5,000 posts
- Septiembre 2025: ~728,000 posts (pico de ingesta)

**Posts por día de la semana:**
- Lunes-Viernes: ~80% (contenido profesional/tecnológico)
- Sábado-Domingo: ~20% (menor actividad)

**Posts por hora del día (UTC):**
- Pico: 14:00-18:00 UTC (~50% del tráfico)
- Valle: 02:00-06:00 UTC (~5% del tráfico)

---

## 🔗 Referencias

### Notebooks Relacionados

1. **`01_silver_dataset_analysis.ipynb`** - Análisis exploratorio completo
2. **`02_gold_enriched_ir_tfidf.ipynb`** - Generación de features enriquecidas
3. **`04_silver_sentimiento_dl.ipynb`** - Etiquetado de sentimiento con DL

### Archivos de Configuración

- `src/config.py` - Configuración de procesamiento SILVER
- `src/silver.py` - Pipeline Bronze → SILVER
- `src/schemas/silver_schema.json` - Schema de validación

### Documentación Relacionada

- `Documents/Technical/data-schemas.md` - Esquemas detallados de datos
- `Documents/Technical/models-comparison.md` - Uso del dataset en modelos
- `Documents/Architecture/arquitectura-detallada.md` - Arquitectura Medallion completa

---

## ✅ Resumen Ejecutivo

### Dataset SILVER está listo para:

✅ **Análisis de sentimientos** (733k posts limpios)  
✅ **Modelado ML/DL** (splits balanceados train/val/test)  
✅ **Ingeniería de características** (texto limpio + metadata rica)  
✅ **Análisis temporal** (evolución de topics, engagement)  
✅ **Experimentación ontológica** (enriquecimiento semántico)  

### Limitaciones conocidas:

⚠️ **Desbalance de clases** (68.5% negativo, 31.5% positivo)  
⚠️ **Sesgo temporal** (mayoría de posts en septiembre 2025)  
⚠️ **Sesgo de subreddits** (technology + artificial = 75% del dataset)  
⚠️ **Idioma dominante** (85% inglés, 12% español)  

### Próximos pasos recomendados:

1. **Rebalanceo de dataset** → SMOTE o undersampling para igualar clases
2. **Ampliación temporal** → Agregar posts de meses anteriores/posteriores
3. **Diversificación de subreddits** → Incluir más subreddits minoritarios
4. **Validación humana** → Etiquetar subset (~1,000 posts) para ground truth

---

**Última actualización:** 29 de Octubre, 2025  
**Mantenedor:** Equipo de Análisis de Sentimiento Reddit  
**Contacto:** Ver `README.md` principal del repositorio
