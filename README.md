# Microbatches Reddit - Análisis de Sentimientos

Proyecto de análisis de sentimientos de posts de Reddit usando arquitectura de microbatches con features baseline y ontológicas.

## Estructura del Proyecto

```
microbatches-reddit/
├── .env.example              # Variables de entorno
├── README.md                 # Este archivo
├── requirements.txt          # Dependencias Python
├── Makefile                 # Comandos de automatización
├── data/
│   ├── bronze/              # Datos crudos (inglés, esquema fijo)
│   ├── silver/              # Datos limpios (español)
│   ├── gold/                # Features A y B
│   └── reports/             # Métricas y predicciones
├── notebooks/
│   └── Entrenamiento_rapido.ipynb  # Notebook de entrenamiento
├── src/
│   ├── config.py            # Configuración central
│   ├── schemas/             # Esquemas JSON de validación
│   ├── ingest.py            # Bronze: ingesta desde Reddit
│   ├── silver.py            # Silver: limpieza y renombrado
│   ├── gold_features.py     # Gold: generación de features
│   ├── predict_A.py         # Predicciones modelo A
│   ├── predict_B.py         # Predicciones modelo B
│   ├── metrics_ab.py        # Comparación A vs B
│   └── ontology/diccionarios/  # Vocabularios ES/EN
└── models/                  # Modelos entrenados (.pkl)
```

## Configuración Rápida

1. **Instalar dependencias:**
```bash
make venv
```

2. **Configurar credenciales:**
```bash
cp .env.example .env
# Editar .env con tus credenciales de Reddit
```

3. **Ejecutar pipeline completo:**
```bash
make all_once
```

## Variables de Entorno

- `REDDIT_CLIENT_ID`: ID de aplicación Reddit
- `REDDIT_CLIENT_SECRET`: Secret de aplicación Reddit  
- `REDDIT_USER_AGENT`: User agent personalizado
- `SUBREDDITS`: Lista de subreddits separados por coma
- `MICROBATCH_LIMIT`: Número de posts por batch
- `MICROBATCH_INTERVAL_SEC`: Intervalo entre batches (0 = una vez)

## Flujo de Trabajo

### 1. Bronze Layer (Inglés)
- Ingesta periódica desde Reddit API
- Esquema fijo con campos core + raw_payload + extras
- Validación estricta de tipos
- Storage: Parquet particionado por timestamp

### 2. Silver Layer (Español)
- Renombrado determinista inglés→español
- Limpieza básica de texto (URLs, mentions)
- Conversión de tipos y fechas
- Storage: single file `silver.parquet`

### 3. Gold Layer (Features)
- **Features A (Baseline)**: longitud, engagement, características temporales
- **Features B (Ontológicas)**: A + conteos de conceptos temáticos
- Diccionarios ES/EN para matching de conceptos
- Storage: `features_A.parquet` y `features_B.parquet`

### 4. Predicciones Paralelas
- Modelo A y B corren en paralelo independiente
- Cada modelo genera tabla de predicciones
- Campos: id, fecha, subreddit, titulo, prediccion, probabilidad

### 5. Métricas y Comparación
- Une predicciones A y B por clave compuesta
- Calcula concordancia, diferencias, métricas por ventana
- Genera visualizaciones de comparación

## Comandos Principales

```bash
# Pipeline por pasos
make ingest      # Descargar posts → bronze/
make silver      # Limpiar bronze → silver/
make features    # Generar features A/B → gold/
make predict_A   # Ejecutar modelo A → reports/predicciones_a.parquet
make predict_B   # Ejecutar modelo B → reports/predicciones_b.parquet
make metrics     # Comparar A vs B → reports/metricas_ab.parquet

# Pipeline completo
make all_once

# Entrenamiento
make notebook    # Abrir Jupyter Lab

# Limpieza
make clean       # Borrar datos y modelos
```

## Archivos Generados

### En `data/reports/`:
- `predicciones_a.parquet`: Resultados modelo baseline
- `predicciones_b.parquet`: Resultados modelo ontológico  
- `metricas_ab.parquet`: Comparación A vs B
- `metricas_ab.csv`: Métricas en formato legible
- `comparacion_ab.png`: Gráficos de comparación

### En `models/`:
- `modelo_a.pkl`: Modelo baseline entrenado
- `modelo_b.pkl`: Modelo ontológico entrenado

## Características Técnicas

- **Sin spanglish**: Bronze en inglés, Silver+ en español puro
- **Esquemas deterministas**: Validación con JSON Schema
- **Paralelización**: A y B corren simultáneamente
- **Reproducible**: Seeds fijos, entorno versionado
- **Local-first**: Sin servicios externos complejos
- **Stack**: polars, duckdb, scikit-learn, pydantic

## Desarrollo

El notebook `Entrenamiento_rapido.ipynb` permite:
1. Cargar datos reales desde Silver
2. Generar features A y B 
3. Entrenar modelos con etiquetado proxy por subreddit
4. Evaluar rendimiento y ablation studies
5. Exportar modelos entrenados

Para desarrollo iterativo, usa datos reales del pipeline en lugar de datos sintéticos.
---
