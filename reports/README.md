# 📊 Reports - Dataset Silver

Esta carpeta contiene documentación detallada y análisis del dataset Silver procesado para el proyecto de análisis de sentimientos de Reddit.

## 📁 Archivos Disponibles

### 📋 `dataset_silver_analysis_report.md`
**Informe principal completo del dataset Silver**

Contiene:
- ✅ Resumen ejecutivo con métricas clave
- 📊 Análisis detallado de la distribución por subreddit
- 📝 Diccionario completo de datos con 88 columnas
- 📈 Estadísticas de engagement y contenido
- 🕒 Análisis temporal (mayo-octubre 2025)
- 🎯 Casos de uso recomendados
- ⚠️ Limitaciones y consideraciones importantes
- 🛠️ Detalles del procesamiento aplicado

**Ideal para:** Comprensión general del dataset, documentación de proyecto, presentaciones

---

### 💻 `dataset_silver_code_examples.md`
**Ejemplos prácticos de código para análisis**

Incluye:
- 🚀 Configuración inicial y carga de datos
- 📊 Análisis exploratorio paso a paso
- 🎯 Preparación de datos para análisis de sentimientos
- 📈 Análisis temporal y detección de tendencias
- 📊 Código para visualizaciones interactivas
- 🔧 Utilidades y funciones de filtrado avanzado
- 🎯 Recetas para análisis específicos

**Ideal para:** Desarrollo de análisis, implementación práctica, referencia de código

---

## 🚀 Inicio Rápido

### 1. Cargar y Explorar el Dataset
```python
import polars as pl

# Cargar dataset
df = pl.read_parquet('../data/silver/silver.parquet')
print(f"Dataset: {len(df):,} registros × {len(df.columns)} columnas")

# Vista rápida
print(df.head())
```

### 2. Análisis Básico de Distribución
```python
# Distribución por subreddit
distribution = df.group_by('subreddit_nombre').agg(
    pl.col('id').count().alias('posts')
).sort('posts', descending=True)
print(distribution)
```

### 3. Preparar Datos para Sentimientos
```python
# Filtrar posts con contenido textual
sentiment_data = df.filter(
    (pl.col('texto_limpio') != "") |
    (pl.col('titulo_limpio').str.len_chars() > 10)
).select([
    'id', 'subreddit_nombre', 'titulo_limpio',
    'texto_limpio', 'puntaje', 'total_comentarios'
])

print(f"Posts listos para análisis: {len(sentiment_data):,}")
```

## 🎯 Casos de Uso Principales

### 📈 1. Análisis de Sentimientos
- **Datos:** 77,308 posts con contenido textual
- **Columnas clave:** `titulo_limpio`, `texto_limpio`
- **Métricas:** `puntaje`, `total_comentarios`, `ratio_upvotes`

### 🔍 2. Análisis de Popularidad
- **Enfoque:** Factores que influyen en el engagement
- **Variables:** Puntaje, comentarios, upvote ratio
- **Segmentación:** Por subreddit y tipo de contenido

### ⏰ 3. Análisis Temporal
- **Período:** Mayo-Octubre 2025 (5 meses)
- **Granularidad:** Diaria, semanal, mensual
- **Aplicaciones:** Tendencias, eventos virales, ciclos de noticias

### 🏘️ 4. Análisis de Comunidades
- **13 subreddits** con características diferentes
- **Comparación** de comportamientos entre comunidades
- **Identificación** de patrones específicos por temática

## 📊 Métricas Clave del Dataset

| Métrica | Valor | Descripción |
|---------|-------|-------------|
| **Total Posts** | 35,855 | Posts únicos procesados (SILVER deduplicado, Nov 2025) |
| **Subreddits** | 13 | Comunidades analizadas |
| **Período** | 5 meses | Mayo-Oct 2025 |
| **Posts con Texto** | 77,308 (10.5%) | Contenido para análisis NLP |
| **Tamaño** | 3.6 GB | En memoria (formato optimizado) |
| **Completitud** | 100% | Sin valores nulos |

## 🏆 Top Subreddits por Volumen

1. **politics** - 112,250 posts (15.3%)
2. **worldnews** - 106,672 posts (14.5%)
3. **technology** - 105,064 posts (14.3%)
4. **technews** - 102,183 posts (13.9%)
5. **Health** - 101,983 posts (13.9%)

## ⚠️ Consideraciones Importantes

### Limitaciones
- **Sesgo de selección:** Solo 13 subreddits específicos
- **Idioma:** Predominantemente inglés (99%+)
- **Contenido textual:** Solo 10.5% tienen texto significativo
- **Período limitado:** 5 meses de datos

### Recomendaciones
- **Filtrar por subreddit** según el análisis objetivo
- **Usar campos limpios** (`titulo_limpio`, `texto_limpio`) para NLP
- **Normalizar métricas** al comparar entre subreddits
- **Considerar contexto temporal** de los datos (2025)

## 🛠️ Herramientas Recomendadas

### Análisis de Datos
- **Polars:** Procesamiento eficiente de datasets grandes
- **Pandas:** Análisis exploratorio y visualizaciones
- **NumPy:** Operaciones numéricas avanzadas

### Visualización
- **Matplotlib/Seaborn:** Gráficos estadísticos
- **Plotly:** Visualizaciones interactivas
- **Altair:** Gramática de gráficos

### NLP y Sentimientos
- **spaCy:** Procesamiento de lenguaje natural
- **NLTK:** Análisis de texto y sentimientos
- **scikit-learn:** Modelos de machine learning
- **Transformers:** Modelos de lenguaje modernos

## 📞 Soporte y Contacto

Para preguntas sobre el dataset o los análisis:

1. **Revisar logs:** `../logs/silver.log` para detalles del procesamiento
2. **Consultar código:** Scripts de procesamiento en `../src/silver.py`
3. **Validar datos:** Usar `../verify_setup.py` para verificaciones

---

*Última actualización: Octubre 12, 2025*
*Dataset generado por el pipeline de procesamiento Silver v2*
