# 🔬 Análisis de Sentimiento en Reddit con Enriquecimiento Ontológico

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

> **Tesis de Ingeniería:** Análisis comparativo de clasificación de sentimientos en posts de Reddit usando TF-IDF baseline vs TF-IDF + features ontológicas (RRO - Reddit Representation Ontology).

**Dataset:** 733,607 posts de 13 subreddits (Agosto-Septiembre 2025)  
**Arquitectura:** Medallion (Bronze → Silver → Gold)  
**Modelos:** Logistic Regression baseline (98.47% acc) vs Enriquecido (68.50% acc con desafíos de desbalance)

---

## 📋 Tabla de Contenidos

- [¿Qué hace este proyecto?](#-qué-hace-este-proyecto)
- [Arquitectura del Sistema](#️-arquitectura-del-sistema)
- [Inicio Rápido](#-inicio-rápido)
- [Estructura del Repositorio](#-estructura-del-repositorio)
- [Pipeline de Ejecución](#-pipeline-de-ejecución)
- [Resultados y Métricas](#-resultados-y-métricas)
- [Documentación Completa](#-documentación-completa)
- [Desarrollo](#-desarrollo)
- [Licencia](#-licencia)

---

## 🎯 ¿Qué hace este proyecto?

Este proyecto implementa un **pipeline completo de análisis de sentimiento** en posts de Reddit, comparando dos enfoques:

1. **Modelo Baseline:** TF-IDF vectorization (5,000 features) → 98.47% accuracy en dataset balanceado (50k posts)
2. **Modelo Enriquecido:** TF-IDF (10,000 features) + 37 features ontológicas (RRO) → 68.50% accuracy en dataset real desbalanceado (733k posts)

### Problema de Investigación

**¿El enriquecimiento ontológico mejora la clasificación de sentimientos en redes sociales?**

**Respuesta actual:** ⚠️ **No en la implementación actual**. El modelo enriquecido sufre degradación (-29.97% accuracy) debido a:
- Desbalance severo de clases (68.5% negativos vs 31.5% positivos)
- Posible ruido en features ontológicas
- Dataset 14.6x más grande que baseline (generalización vs overfitting)

Ver [Comparación de Modelos](Documents/Technical/models-comparison.md) para análisis completo.

---

## 🏗️ Arquitectura del Sistema

### Diagrama de Contexto (C4 Nivel 1)

```mermaid
C4Context
    title Sistema de Análisis de Sentimiento en Reddit

    Person(researcher, "Investigador", "Analiza sentimientos en Reddit")
    System(sentiment_sys, "Sistema de Análisis", "Pipeline automatizado de extracción a predicción")
    System_Ext(reddit, "Reddit API", "PRAW")
    System_Ext(rro, "Ontología RRO", "OWL + SHACL")

    Rel(researcher, sentiment_sys, "Ejecuta pipeline", "make, notebooks")
    Rel(sentiment_sys, reddit, "Extrae posts", "PRAW")
    Rel(sentiment_sys, rro, "Enriquece features", "RDFLib, SPARQL")
```

### Arquitectura Medallion

```mermaid
graph LR
    A[Reddit API] -->|PRAW| B[Bronze Layer]
    B -->|Polars<br/>Limpieza| C[Silver Layer<br/>733k posts]
    C -->|RDFLib<br/>TF-IDF| D[Gold Layer<br/>10k features]
    D -->|scikit-learn| E[Modelos<br/>Baseline + Enriched]
    E --> F[Artifacts<br/>Métricas]

    style B fill:#ff9,stroke:#333,stroke-width:2px
    style C fill:#9f9,stroke:#333,stroke-width:2px
    style D fill:#99f,stroke:#333,stroke-width:2px
    style E fill:#f99,stroke:#333,stroke-width:2px
```

**Capas:**
- **Bronze:** Datos crudos por subreddit (Parquet)
- **Silver:** Dataset limpio, deduplicado, con idioma detectado (`silver.parquet`)
- **Gold:** Features enriquecidas (TF-IDF + ontología)
- **Artifacts:** Modelos entrenados + métricas JSON

Ver [Arquitectura Detallada](Documents/Architecture/architecture-overview.md) para más diagramas.

---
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

## 🚀 Inicio Rápido

### Requisitos
- **Python:** 3.12+
- **RAM:** 8 GB mínimo (16 GB recomendado)
- **Disco:** 10 GB libres
- **OS:** macOS / Linux / Windows WSL2

### Instalación

```bash
# 1. Clonar repositorio
git clone https://github.com/feliperosero/analisis_sentimental_reddit.git
cd tesis-analisis-sentimantal-reddit-v2

# 2. Crear virtual environment
python3.12 -m venv .venv
source .venv/bin/activate  # macOS/Linux

# 3. Instalar dependencias
pip install --upgrade pip
pip install -r requirements.txt

# 4. Configurar credenciales Reddit
cp .env.example .env
# Editar .env con tus credenciales (ver https://www.reddit.com/prefs/apps)

# 5. Validar setup
make validate-setup
```

### Ejecución del Pipeline

```bash
# Pipeline completo (todas las fases)
make all_once  # ~60-90 minutos

# O paso por paso:
make ingest      # Extraer posts de Reddit → Bronze
make silver      # Limpiar y optimizar → Silver
make features    # Enriquecimiento ontológico → Gold
make predict     # Entrenar modelos baseline + enriched
make metrics     # Comparar A vs B y generar reportes
```

Ver [Deployment Guide](Documents/Operations/deployment.md) para configuración avanzada.

---
