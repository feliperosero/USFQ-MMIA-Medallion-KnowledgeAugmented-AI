# 📋 PLAN DE REFACTORIZACIÓN DEL REPOSITORIO

**Proyecto:** `tesis-analisis-sentimantal-reddit-v2`  
**Fecha:** 29 de Octubre, 2025  
**Tipo:** Dry-run (sin cambios aplicados)  
**Stack detectado:** Python + Jupyter + Ontología OWL + scikit-learn + RDFLib  

---

## 🎯 RESUMEN EJECUTIVO

Este plan reorganiza documentación dispersa, archiva temporales y unifica el README.md sin tocar código fuente ni modelos. **Cero cambios destructivos**. Solo movimientos seguros y actualización de enlaces.

### Hallazgos clave:
- ✅ **30 archivos de documentación** (.md) detectados en 8 ubicaciones diferentes
- ⚠️ **19 archivos `.DS_Store`** (macOS metadata) candidatos a Deprecated/
- ✅ **6 notebooks** en uso activo (análisis, entrenamiento, visualización)
- ✅ **Stack Python bien organizado** con requirements.txt y Makefile funcional
- ⚠️ Documentación **duplicada/dispersa** en `Documents/`, `notebooks/`, `outputs/`, `reports/`, `src/ontology/`
- ⚠️ No existe documentación de arquitectura (C4, secuencia) reproducible en Mermaid/PlantUML

---

## 📊 INVENTARIO DE DOCUMENTACIÓN

### Archivos Markdown detectados (30 total):

| # | Ubicación | Archivo | Título/Propósito | Acción Propuesta |
|---|-----------|---------|------------------|------------------|
| 1 | `./` | `README.md` | General del proyecto | **Actualizar** (unificar funcional+técnico+arquitectura) |
| 2 | `./Documents/` | `ARQUITECTURA_Y_ENRIQUECIMIENTO_ONTOLOGICO.md` | Arquitectura detallada (1405 líneas) | **Mover** → `Documents/Architecture/` |
| 3 | `./Documents/` | `ENVIRONMENT_SETUP.md` | Setup de entorno | **Mover** → `Documents/Operations/` |
| 4 | `./Documents/` | `Estrategias_Filtrado_IA_Analisis_Comparativo.md` | Estrategias de filtrado | **Mover** → `Documents/Technical/` |
| 5 | `./Documents/` | `Estructura de datos.md` | Esquemas de datos | **Mover** → `Documents/Technical/` |
| 6 | `./Documents/` | `PROBLEMA_PREDICCION_BASELINE.md` | Problema y baseline | **Mover** → `Documents/Functional/` |
| 7 | `./Documents/` | `TROUBLESHOOTING_TERMINAL.md` | Troubleshooting | **Mover** → `Documents/Operations/` |
| 8 | `./Documents/Ontologia/` | `competency-questions.md` | Preguntas de competencia | **Consolidar** con `Ontology/` (duplicado) |
| 9 | `./Documents/Ontologia/` | `conceptual-model.md` | Modelo conceptual | **Consolidar** con `Ontology/` |
| 10 | `./Documents/Ontologia/` | `Estrategia_ontología.md` | Estrategia ontológica | **Consolidar** con `Ontology/` |
| 11 | `./Documents/Ontologia/` | `evaluation-results.md` | Resultados evaluación | **Consolidar** con `Ontology/` |
| 12 | `./Documents/Ontologia/` | `ONTOLOGY_CHECKLIST.md` | Checklist ontológico | **Consolidar** con `Ontology/` |
| 13 | `./Documents/Ontology/` | `README_ONTOLOGY.md` | README ontología | **Mover** → `Documents/Technical/Ontology/` |
| 14 | `./notebooks/` | `EJECUCION_COMPLETADA.md` | Log de ejecución | **Mover** → `Deprecated/Notebooks/` (temporal) |
| 15 | `./notebooks/` | `ONTOLOGY_VIZ_README.md` | README visualización | **Mover** → `outputs/ontology_viz/` (pertenece a outputs) |
| 16 | `./outputs/ontology_viz/` | `README.md` | README viz | **Mantener** (ubicación correcta) |
| 17 | `./outputs/ontology_viz/` | `VALIDACION_RESULTADOS.md` | Validación viz | **Mantener** |
| 18 | `./reports/` | `eval_enriched_vs_baseline.md` | Evaluación comparativa | **Mantener** (output científico) |
| 19 | `./reports/` | `README.md` | README reportes | **Mantener** |
| 20-29 | `./src/ontology/ontology_protege/` | Varios (CHANGELOG, INDEX, README, etc.) | Docs de ontología Protégé | **Mover** → `Documents/Technical/Ontology/Protege/` |

### ⚠️ DUPLICACIÓN DETECTADA:
- **`Documents/Ontologia/` vs `Documents/Ontology/`**: Contenido similar en español e inglés. **Acción**: Consolidar en `Documents/Technical/Ontology/` con versiones ES/EN claramente nombradas.

---

## 🗂️ ARCHIVOS TEMPORALES Y OBSOLETOS

### .DS_Store (macOS metadata) - 19 archivos:
```
./.DS_Store
./data/.DS_Store
./data/bronze/.DS_Store
./data/bronze/artificial/2025/09/.DS_Store
./data/bronze/business/.DS_Store
./data/bronze/business/2025/09/.DS_Store
./data/bronze/Economics/.DS_Store
./data/bronze/Health/.DS_Store
./data/bronze/politics/.DS_Store
./data/bronze/politics/2025/.DS_Store
./data/bronze/technews/.DS_Store
./data/bronze/technology/.DS_Store
./data/bronze/worldnews/.DS_Store
./data/gold/.DS_Store
./Documents/.DS_Store
./notebooks/.DS_Store
./reports/.DS_Store
./src/.DS_Store
./src/ontology/.DS_Store
./src/ontology/ontology_protege/.DS_Store
```

**Acción:** Mover todos a `Deprecated/MacOS_Metadata/` con timestamp.

### Directorios de cache/temporales:
**NO detectados** `__pycache__` en el código fuente (están solo en `.venv`, que es correcto).

### Notebooks potencialmente obsoletos:
- `notebooks/lightning_logs/version_0` a `version_5`: Logs de entrenamiento PyTorch Lightning.
  - **Acción**: Si no están referenciados en notebooks activos, mover a `Deprecated/Training_Logs/`

---

## 🏗️ ESTRUCTURA ACTUAL vs PROPUESTA

### ÁRBOL ACTUAL (simplificado):

```
tesis-analisis-sentimantal-reddit-v2/
├── README.md                          # General (existente, necesita actualización)
├── Makefile                           # Pipeline automation ✅
├── requirements.txt                   # Dependencias Python ✅
├── .env.example                       # (no detectado, crear?)
├── artifacts/                         # Modelos y checkpoints ✅
├── data/                              # Medallion architecture (Bronze/Silver/Gold) ✅
├── Documents/
│   ├── *.md (7 archivos raíz)        # ⚠️ Dispersos, sin categorización
│   ├── Ontologia/                     # ⚠️ Duplicado con Ontology/
│   └── Ontology/
├── logs/                              # ✅ Logs del sistema
├── models/                            # ✅ Modelos entrenados
├── notebooks/                         # ✅ 6 notebooks activos + 2 READMEs
│   ├── *.ipynb (6 notebooks)
│   ├── EJECUCION_COMPLETADA.md       # ⚠️ Temporal
│   ├── ONTOLOGY_VIZ_README.md        # ⚠️ Mal ubicado
│   └── lightning_logs/               # ⚠️ Logs viejos
├── outputs/                           # ✅ Outputs de visualización
├── reports/                           # ✅ Reportes científicos
├── src/                               # ✅ Código fuente bien organizado
│   ├── features/
│   ├── ontology/
│   │   ├── diccionarios/
│   │   └── ontology_protege/         # ⚠️ Contiene 8 .md
│   ├── quality/
│   └── schemas/
└── .DS_Store (19 archivos)           # ⚠️ Basura macOS
```

### ÁRBOL PROPUESTO:

```
tesis-analisis-sentimantal-reddit-v2/
├── README.md                          # 🆕 ACTUALIZADO: Funcional + Técnico + Arquitectura
├── Makefile
├── requirements.txt
├── activate_env.sh                    # Mantener (scripts útiles)
├── activate_env_simple.sh
├── verify_setup.py                    # Mantener
├── validate_ingest_process.py         # Mantener
│
├── Documents/                         # 🆕 REORGANIZADO
│   ├── Functional/                    # 🆕 Requerimientos, casos de uso
│   │   ├── PROBLEMA_PREDICCION_BASELINE.md
│   │   └── use-cases.md               # 🆕 Generar desde análisis
│   │
│   ├── Technical/                     # 🆕 Diseño, esquemas, APIs
│   │   ├── data-schemas.md            # Renombrado de "Estructura de datos.md"
│   │   ├── filtrado-estrategias.md    # Renombrado
│   │   ├── dataset-silver-eda.md      # 🆕 EDA completo del dataset SILVER
│   │   ├── models-comparison.md       # 🆕 Comparación baseline vs enriquecido
│   │   └── Ontology/                  # 🆕 Unificado (Ontologia + Ontology)
│   │       ├── README.md              # Index de docs ontológicas
│   │       ├── competency-questions.md
│   │       ├── conceptual-model.md
│   │       ├── estrategia.md
│   │       ├── evaluation-results.md
│   │       ├── checklist.md
│   │       └── Protege/               # Docs específicas de Protégé
│   │           ├── CHANGELOG_RRO_2025-10-28.md
│   │           ├── INDEX.md
│   │           ├── README.md
│   │           ├── RESUMEN_EJECUTIVO.md
│   │           ├── VALIDATION_GUIDE.md
│   │           └── validation_reports/ (mantener)
│   │
│   ├── Architecture/                  # 🆕 Diagramas y topología
│   │   ├── architecture-overview.md   # 🆕 Generar con Mermaid C4
│   │   ├── arquitectura-detallada.md  # Renombrado de ARQUITECTURA_Y_ENRIQUECIMIENTO_ONTOLOGICO.md
│   │   ├── sequence-core-flows.md     # 🆕 Generar secuencias clave
│   │   └── deployment.md              # 🆕 Topología local/CI
│   │
│   ├── Operations/                    # 🆕 Deploy, CI/CD, troubleshooting
│   │   ├── environment-setup.md       # Renombrado de ENVIRONMENT_SETUP.md
│   │   ├── troubleshooting.md         # Renombrado de TROUBLESHOOTING_TERMINAL.md
│   │   └── testing-guide.md           # 🆕 Cómo correr tests
│   │
│   └── References/                    # 🆕 Papers, glosario, licencias
│       ├── glossary.md                # 🆕 Glosario de términos
│       ├── bibliography.md            # 🆕 Referencias científicas
│       └── LICENSE                    # Mantener/crear si existe
│
├── Deprecated/                        # 🆕 TODO lo obsoleto/temporal
│   ├── INDEX.md                       # 🆕 Registro origen→destino+motivo
│   ├── MacOS_Metadata/                # .DS_Store archivados
│   ├── Notebooks/                     # Logs y documentos temporales
│   │   ├── EJECUCION_COMPLETADA.md
│   │   └── ONTOLOGY_VIZ_README.md     # Reubicar a outputs/ontology_viz/
│   └── Training_Logs/                 # lightning_logs si no se usan
│       └── lightning_logs/
│
├── artifacts/                         # ✅ Mantener sin cambios
├── data/                              # ✅ Mantener sin cambios
├── logs/                              # ✅ Mantener sin cambios
├── models/                            # ✅ Mantener sin cambios
├── notebooks/                         # ✅ Mantener notebooks + limpiar
│   ├── 01_silver_dataset_analysis.ipynb
│   ├── 01_gold_baseline_ir_tfidf_v2.ipynb
│   ├── 02_gold_enriched_ir_tfidf.ipynb
│   ├── 02_gold_enriched_sentiment.ipynb
│   ├── 03_gold_ontology_viz.ipynb
│   └── 04_silver_sentimiento_dl.ipynb
│
├── outputs/                           # ✅ Mantener
│   └── ontology_viz/
│       ├── README.md
│       ├── ONTOLOGY_VIZ_README.md    # 🆕 Mover desde notebooks/
│       └── VALIDACION_RESULTADOS.md
│
├── reports/                           # ✅ Mantener (outputs científicos)
├── src/                               # ✅ Mantener código sin cambios
│   ├── (código fuente intacto)
│   └── ontology/ontology_protege/     # Docs movidos a Documents/
│
└── .gitignore                         # 🆕 Actualizar (ignorar .DS_Store)
```

---

## 📝 TABLA DE MOVIMIENTOS PLANEADOS

| Origen | Destino | Motivo | Tipo |
|--------|---------|--------|------|
| `./Documents/ARQUITECTURA_Y_ENRIQUECIMIENTO_ONTOLOGICO.md` | `Documents/Architecture/arquitectura-detallada.md` | Clasificación clara | MOVER |
| `./Documents/ENVIRONMENT_SETUP.md` | `Documents/Operations/environment-setup.md` | Docs operacionales | MOVER |
| `./Documents/Estrategias_Filtrado_IA_Analisis_Comparativo.md` | `Documents/Technical/filtrado-estrategias.md` | Docs técnicas | MOVER |
| `./Documents/Estructura de datos.md` | `Documents/Technical/data-schemas.md` | Renombrado + clasificación | MOVER+RENOMBRAR |
| `./Documents/PROBLEMA_PREDICCION_BASELINE.md` | `Documents/Functional/PROBLEMA_PREDICCION_BASELINE.md` | Descripción funcional | MOVER |
| `./Documents/TROUBLESHOOTING_TERMINAL.md` | `Documents/Operations/troubleshooting.md` | Operaciones | MOVER |
| `./Documents/Ontologia/*.md` (5 archivos) | `Documents/Technical/Ontology/` | Consolidar duplicados | MOVER+CONSOLIDAR |
| `./Documents/Ontology/README_ONTOLOGY.md` | `Documents/Technical/Ontology/README.md` | Renombrado | MOVER+RENOMBRAR |
| `./src/ontology/ontology_protege/*.md` (8 archivos) | `Documents/Technical/Ontology/Protege/` | Separar docs de código | MOVER |
| `./notebooks/EJECUCION_COMPLETADA.md` | `Deprecated/Notebooks/EJECUCION_COMPLETADA_2025-10-29.md` | Log temporal | ARCHIVAR |
| `./notebooks/ONTOLOGY_VIZ_README.md` | `outputs/ontology_viz/ONTOLOGY_VIZ_README.md` | Pertenece a outputs | MOVER |
| `./notebooks/lightning_logs/` | `Deprecated/Training_Logs/lightning_logs_2025-10-29/` | Logs viejos (si no se usan) | ARCHIVAR |
| `./**/.DS_Store` (19 archivos) | `Deprecated/MacOS_Metadata/.DS_Store_archived_2025-10-29/` | Metadata macOS | ARCHIVAR |

**Total de movimientos:** ~42 archivos (30 docs + 19 .DS_Store + logs)

---

## 🆕 DOCUMENTOS A CREAR

### 1. `README.md` (actualizar existente)
**Secciones nuevas/actualizadas:**
- ✅ Resumen funcional (¿Qué resuelve? ¿Para quién?)
- ✅ Arquitectura global con diagrama Mermaid (C4 nivel 1)
- ✅ Guía rápida: requisitos, instalación, `make all_once`
- ✅ Cómo correr tests (pytest si existe, o validaciones)
- ✅ Estructura del repo (árbol abreviado post-refactorización)
- ✅ Enlaces a `Documents/` (evitar redundancia)

### 2. `Documents/Architecture/architecture-overview.md`
**Contenido:**
- Diagrama Mermaid C4 nivel 1/2 (Contexto + Contenedores)
- Descripción de capas: Bronze → Silver → Gold
- Componentes: PRAW, Polars, scikit-learn, RDFLib, PyTorch
- Flujo de datos simplificado

### 3. `Documents/Architecture/sequence-core-flows.md`
**Contenido:**
- Secuencia 1: Pipeline de ingesta (Reddit API → Bronze → Silver → Gold)
- Secuencia 2: Entrenamiento baseline vs enriquecido
- Secuencia 3: Inferencia y comparación A/B
- Diagramas en Mermaid

### 4. `Documents/Architecture/deployment.md`
**Contenido:**
- Topología local (venv, Makefile)
- Cómo agregar CI/CD (GitHub Actions template si se desea)
- Variables de entorno (`.env.example`)
- Notas de despliegue (si aplica)

### 5. `Documents/Operations/testing-guide.md`
**Contenido:**
- Cómo correr validaciones (`make validate`, `make validate-ingest`)
- Cómo correr notebooks como tests (papermill si se usa)
- Coverage esperado (si aplica)

### 6. `Documents/References/glossary.md`
**Contenido:**
- Glosario de términos: TF-IDF, Medallion, OWL, SHACL, etc.
- Referencias a ontología RRO

### 7. `Documents/References/bibliography.md`
**Contenido:**
- Papers relacionados con análisis de sentimiento
- Referencias de ontologías (OWL, SHACL)
- Documentación de Reddit API

### 8. `Documents/Technical/dataset-silver-eda.md` ✨ NUEVO
**Contenido:**
- **Descripción del Dataset SILVER**:
  - Ubicación: `data/silver/silver.parquet`
  - Dimensiones: 733,607 filas x 129 columnas
  - Rango temporal: Agosto 2025 - Septiembre 2025
  - 13 subreddits relacionados con IA
- **Análisis Exploratorio de Datos (EDA)**:
  - Evolución temporal de posts por subreddit
  - Distribución de clases (positivo/negativo/neutral)
  - Características de texto (longitud, idioma, limpieza)
  - Análisis de calidad de datos
- **Optimizaciones aplicadas**:
  - Limpieza de URLs, mentions, caracteres especiales
  - Detección de idioma (español/inglés)
  - Normalización de campos temporales
  - Deduplicación por ID
  - Storage optimizado en formato Parquet
- **Versiones del dataset**:
  - `silver.parquet`: Dataset principal completo
  - `train.parquet`, `val.parquet`, `test.parquet`: Splits para entrenamiento
  - `silver_sentimiento_IA.parquet`: Con etiquetas de sentimiento inferidas
- **Referencia al notebook**: `notebooks/01_silver_dataset_analysis.ipynb`

### 9. `Documents/Technical/models-comparison.md` ✨ NUEVO
**Contenido:**
- **Modelo Baseline (sin enriquecer)**:
  - Algoritmo: Regresión Logística
  - Features: TF-IDF (5,000 términos)
  - Dataset: 40,000 muestras entrenamiento, 10,000 test
  - Métricas:
    - Accuracy: **98.47%**
    - F1-Score: **98.48%**
    - ROC-AUC: **99.66%**
    - Recall Positivo: 98.82%
    - Recall Negativo: 98.12%
  - Matriz de confusión: [[4906, 94], [59, 4941]]
  - Falsos positivos: 94, Falsos negativos: 59
  - Problemas detectados: Posible overfitting al dataset reducido

- **Modelo Enriquecido (con ingeniería de características)**:
  - Algoritmo: Regresión Logística
  - Features: TF-IDF (10,000 términos) + **37 features ontológicas**
  - Dataset completo: 713,287 muestras (570,629 train, 142,658 test)
  - Features ontológicas:
    - Clasificación inferida de contenido
    - Agregaciones de autor y subreddit
    - Características temporales
    - Normalizaciones contextuales
    - 18 señales binarias ontológicas
  - Métricas:
    - Accuracy: **68.50%**
    - F1-Macro: **40.65%**
    - ROC-AUC: **62.46%**
    - F1-Binary: 0.00% (degradación severa)
  - Problemas detectados:
    - **Degradación crítica** vs baseline (-29.97% accuracy)
    - **Desbalance severo** de clases (31.5% positivos, 68.5% negativos)
    - Modelo sesgado hacia clase mayoritaria
    - Posible ruido en features ontológicas

- **Comparación Detallada**:
  - **Accuracy**: Baseline 98.47% vs Enriquecido 68.50% (**-29.97%**)
  - **F1-Macro**: Baseline N/A vs Enriquecido 40.65%
  - **ROC-AUC**: Baseline 99.66% vs Enriquecido 62.46% (**-37.20%**)
  - **Complejidad**: Baseline 5,000 features vs Enriquecido 10,037 features (+100.74%)
  - **Dataset**: Baseline 50k muestras vs Enriquecido 713k muestras (**+1,326%**)

- **Análisis de Trade-offs**:
  - El modelo baseline logra métricas excepcionales pero en dataset reducido
  - El modelo enriquecido opera en dataset realista (733k posts) con degradación
  - Incremento de complejidad (+5,037 features) no mejora performance
  - F1-Macro del enriquecido (40.65%) muestra balance insuficiente entre clases

- **Diagnóstico y Recomendaciones**:
  - ✅ **Rebalanceo de dataset**: SMOTE o undersampling
  - ✅ **Ajuste de hiperparámetros**: `class_weight='balanced'` (aplicado pero insuficiente)
  - ✅ **Feature selection**: Aplicar selección en características ontológicas
  - ✅ **Cross-validation estratificada**: 5-fold CV aplicado
  - ✅ **Optimización de umbral de decisión**: Ajustar threshold para mejor balance
  - ✅ **Analizar calidad de enriquecimiento semántico**: Revisar ontología RRO

- **Conclusiones**:
  - **Baseline**: Excelente para dataset reducido y balanceado (problema proxy)
  - **Enriquecido**: Dataset realista con desafíos de desbalance y complejidad
  - **Gap de investigación**: Requiere técnicas avanzadas (ensemble, deep learning)
  - **Valor de la ontología**: Potencial no aprovechado por desbalance de datos

- **Archivos de referencia**:
  - Baseline: `artifacts/metrics_baseline.json`, `notebooks/01_gold_baseline_ir_tfidf_v2.ipynb`
  - Enriquecido: `artifacts/metrics_enriched.json`, `notebooks/02_gold_enriched_ir_tfidf.ipynb`
  - Comparación: `artifacts/enriched_vs_baseline_comparison.json`, `reports/eval_enriched_vs_baseline.md`
  - Diagnóstico: `artifacts/scientific_diagnosis_enriched_vs_baseline.json`

### 10. `Deprecated/INDEX.md`
**Contenido:**
```markdown
# Deprecated Files Index

## Archivos archivados el 2025-10-29

### MacOS Metadata
- Origen: `./**/.DS_Store` (19 archivos)
- Destino: `Deprecated/MacOS_Metadata/`
- Motivo: Metadata de sistema macOS sin valor funcional

### Notebooks Temporales
- Origen: `notebooks/EJECUCION_COMPLETADA.md`
- Destino: `Deprecated/Notebooks/`
- Motivo: Log de ejecución temporal, reemplazado por logs/ persistentes

### Training Logs
- Origen: `notebooks/lightning_logs/`
- Destino: `Deprecated/Training_Logs/`
- Motivo: Logs antiguos de PyTorch Lightning (version_0 a version_5)
```

---

## 🔍 DUPLICADOS DETECTADOS Y RESOLUCIÓN

### Caso 1: `Documents/Ontologia/` vs `Documents/Ontology/`
**Análisis:**
- `Ontologia/`: 5 archivos en español
- `Ontology/`: 1 archivo README en inglés

**Resolución:**
- Consolidar en `Documents/Technical/Ontology/`
- Renombrar archivos con sufijo `_es` o `_en` si hay duplicación exacta
- Mantener versión más reciente en caso de contenido idéntico
- Crear `README.md` índice unificado

### Caso 2: `notebooks/ONTOLOGY_VIZ_README.md` vs `outputs/ontology_viz/README.md`
**Análisis:**
- Ambos documentan visualización de ontología
- `outputs/ontology_viz/` es la ubicación lógica (outputs del proceso)

**Resolución:**
- Mover `notebooks/ONTOLOGY_VIZ_README.md` → `outputs/ontology_viz/`
- Si contenido es diferente, consolidar en un solo `README.md`

---

## ⚙️ AJUSTES MÍNIMOS DE CÓDIGO

### Archivos con rutas a documentación (requieren actualización):

#### 1. `README.md` (raíz)
**Cambios:**
- Actualizar enlaces a `Documents/`
- Agregar sección "Arquitectura" con enlace a `Documents/Architecture/`
- Agregar sección "Documentación Técnica" con enlaces organizados

#### 2. `Makefile`
**Cambios:** ❌ **NINGUNO** (no referencia docs)

#### 3. Notebooks (si referencian docs)
**Acción:** 
- Buscar en notebooks referencias a rutas relativas de docs
- Actualizar solo si hay broken links tras movimientos

#### 4. `.gitignore`
**Cambios:**
```gitignore
# Agregar
**/.DS_Store
.DS_Store
**/Thumbs.db
*.tmp
*.bak
*.old
```

---

## 🧪 VALIDACIÓN POST-REFACTORIZACIÓN

### Tests automáticos a ejecutar:

```bash
# 1. Validar entorno (no debe cambiar)
make validate

# 2. Validar ingesta (no debe cambiar)
make validate-ingest

# 3. Correr pipeline completo (debe funcionar sin cambios)
make all_once

# 4. Verificar notebooks (abrir y ejecutar primera celda)
jupyter lab

# 5. Verificar enlaces en README.md
# Manual: abrir README.md y click en enlaces a Documents/
```

### Checklist de validación:

- [ ] Todos los comandos `make` funcionan sin errores
- [ ] README.md tiene enlaces válidos (relativos)
- [ ] `Documents/` está organizado por categoría
- [ ] `Deprecated/INDEX.md` documenta todo lo archivado
- [ ] No hay archivos `.DS_Store` en git
- [ ] Notebooks abren sin errores
- [ ] Pipeline `make all_once` completa exitosamente
- [ ] Diagramas Mermaid renderizan correctamente en GitHub

---

## 📦 PLAN DE COMMITS (Post-confirmación)

### Commit 1: `chore(docs): inventario y plan de reorganización`
```bash
git add PLAN.md
git commit -m "chore(docs): inventario y plan de reorganización"
```

### Commit 2: `refactor(docs): crear estructura Documents/ categorizada`
```bash
# Crear directorios nuevos
mkdir -p Documents/{Functional,Technical/Ontology/Protege,Architecture,Operations,References}
git add Documents/
git commit -m "refactor(docs): crear estructura Documents/ categorizada"
```

### Commit 3: `refactor(docs): mover documentación a categorías`
```bash
# Mover archivos según tabla de movimientos
git mv Documents/ARQUITECTURA_Y_ENRIQUECIMIENTO_ONTOLOGICO.md Documents/Architecture/arquitectura-detallada.md
# ... (resto de movimientos)
git commit -m "refactor(docs): mover documentación a Documents/Functional, Technical, Architecture, Operations"
```

### Commit 4: `chore(repo): archivar temporales en Deprecated/`
```bash
mkdir -p Deprecated/{MacOS_Metadata,Notebooks,Training_Logs}
# Mover .DS_Store, logs, etc.
git add Deprecated/
git commit -m "chore(repo): archivar .DS_Store y logs temporales en Deprecated/"
```

### Commit 5: `docs(architecture): agregar diagramas Mermaid y enlaces`
```bash
# Crear nuevos docs (architecture-overview.md, sequence-core-flows.md, deployment.md)
git add Documents/Architecture/
git commit -m "docs(architecture): agregar diagramas Mermaid y documentación de arquitectura"
```

### Commit 6: `docs(readme): actualizar README.md con estructura unificada`
```bash
git add README.md
git commit -m "docs(readme): actualizar README.md con arquitectura, enlaces y estructura"
```

### Commit 7: `chore(gitignore): ignorar archivos macOS y temporales`
```bash
git add .gitignore
git commit -m "chore(gitignore): ignorar .DS_Store y archivos temporales"
```

### Commit 8: `test(ci): validar pipeline y actualizar enlaces`
```bash
# Correr validaciones
make validate
make validate-ingest
git add . (si hay ajustes de rutas)
git commit -m "test(ci): validar pipeline tras refactorización de docs"
```

---

## 🚨 RIESGOS Y MITIGACIÓN

| Riesgo | Probabilidad | Impacto | Mitigación |
|--------|--------------|---------|------------|
| Enlaces rotos en notebooks | Media | Bajo | Buscar referencias a docs antes de mover, actualizar rutas |
| README.md enlaces invalidos | Alta | Medio | Usar rutas relativas validadas, probar en GitHub preview |
| Pérdida de docs al consolidar duplicados | Baja | Alto | **Siempre mover, nunca borrar**. Comparar contenido antes de consolidar |
| Pipeline roto por rutas de ontología | Baja | Alto | `src/ontology/ontology_protege/` solo contiene OWL+SHACL, docs no usados en runtime |
| Tests fallan post-refactorización | Baja | Medio | Correr `make validate` antes y después, rollback si falla |

### Mitigaciones generales:
- ✅ **Branch separado**: `refactor/docs-reorganization`
- ✅ **Dry-run completo** antes de aplicar
- ✅ **Backups** antes de mover (commit previo)
- ✅ **Testing iterativo** tras cada commit

---

## 📋 CHECKLIST PRE-APLICACIÓN

Antes de ejecutar el plan, confirmar:

- [ ] He leído el PLAN.md completo
- [ ] Entiendo la tabla de movimientos
- [ ] Tengo backup/commit limpio del estado actual
- [ ] Estoy en un branch separado (`git checkout -b refactor/docs-reorganization`)
- [ ] He validado que el pipeline funciona (`make all_once`)
- [ ] Acepto que NO se borrará nada (solo movimientos)
- [ ] Acepto crear `Deprecated/` para archivos temporales

---

## 🎯 CRITERIOS DE ÉXITO

La refactorización será exitosa si:

1. ✅ **README.md autocontenible**: En 5 minutos alguien puede clonar, entender y correr el proyecto
2. ✅ **Documentación categorizada**: Functional, Technical, Architecture, Operations, References
3. ✅ **Cero duplicados**: Ontologia+Ontology consolidados, READMEs unificados
4. ✅ **Enlaces válidos**: Todos los links relativos funcionan en GitHub
5. ✅ **Pipeline funcional**: `make all_once` completa sin errores
6. ✅ **Diagramas reproducibles**: Arquitectura en Mermaid (source + preview)
7. ✅ **Deprecated/ documentado**: INDEX.md con origen→destino+motivo
8. ✅ **Cero archivos basura**: .DS_Store archivados, no en git

---

## 📞 PRÓXIMOS PASOS (esperando confirmación)

1. **Revisar este PLAN.md** y aprobar/rechazar/modificar
2. **Confirmar tabla de movimientos** (agregar/quitar archivos)
3. **Aprobar documentos nuevos a crear** (architecture-overview.md, etc.)
4. **Ejecutar commits atómicos** según plan
5. **Validar pipeline y tests** tras cada commit
6. **Crear Pull Request** con checklist completo

---

## 📎 ANEXOS

### A. Árbol propuesto completo (nivel 3)

```
tesis-analisis-sentimantal-reddit-v2/
├── README.md
├── Makefile
├── requirements.txt
├── activate_env.sh
├── activate_env_simple.sh
├── verify_setup.py
├── validate_ingest_process.py
├── .gitignore (actualizado)
│
├── Documents/
│   ├── Functional/
│   │   ├── PROBLEMA_PREDICCION_BASELINE.md
│   │   └── use-cases.md (nuevo)
│   ├── Technical/
│   │   ├── data-schemas.md
│   │   ├── filtrado-estrategias.md
│   │   ├── dataset-silver-eda.md (nuevo - EDA dataset SILVER)
│   │   ├── models-comparison.md (nuevo - Comparación modelos)
│   │   └── Ontology/
│   │       ├── README.md
│   │       ├── competency-questions.md
│   │       ├── conceptual-model.md
│   │       ├── estrategia.md
│   │       ├── evaluation-results.md
│   │       ├── checklist.md
│   │       └── Protege/
│   │           ├── CHANGELOG_RRO_2025-10-28.md
│   │           ├── INDEX.md
│   │           ├── README.md
│   │           ├── RESUMEN_EJECUTIVO.md
│   │           ├── VALIDATION_GUIDE.md
│   │           └── validation_reports/
│   ├── Architecture/
│   │   ├── architecture-overview.md (nuevo, Mermaid C4)
│   │   ├── arquitectura-detallada.md
│   │   ├── sequence-core-flows.md (nuevo, Mermaid)
│   │   └── deployment.md (nuevo)
│   ├── Operations/
│   │   ├── environment-setup.md
│   │   ├── troubleshooting.md
│   │   └── testing-guide.md (nuevo)
│   └── References/
│       ├── glossary.md (nuevo)
│       ├── bibliography.md (nuevo)
│       └── LICENSE (mantener/crear)
│
├── Deprecated/
│   ├── INDEX.md (nuevo)
│   ├── MacOS_Metadata/
│   │   └── .DS_Store_archived_2025-10-29/ (19 archivos)
│   ├── Notebooks/
│   │   ├── EJECUCION_COMPLETADA_2025-10-29.md
│   │   └── (otros temporales si existen)
│   └── Training_Logs/
│       └── lightning_logs_2025-10-29/
│
├── artifacts/ (sin cambios)
├── data/ (sin cambios)
├── logs/ (sin cambios)
├── models/ (sin cambios)
│
├── notebooks/
│   ├── 01_silver_dataset_analysis.ipynb
│   ├── 01_gold_baseline_ir_tfidf_v2.ipynb
│   ├── 02_gold_enriched_ir_tfidf.ipynb
│   ├── 02_gold_enriched_sentiment.ipynb
│   ├── 03_gold_ontology_viz.ipynb
│   └── 04_silver_sentimiento_dl.ipynb
│
├── outputs/
│   └── ontology_viz/
│       ├── README.md (mantener)
│       ├── ONTOLOGY_VIZ_README.md (movido desde notebooks/)
│       └── VALIDACION_RESULTADOS.md
│
├── reports/ (sin cambios)
└── src/ (sin cambios)
```

### B. Comandos de validación post-refactorización

```bash
# Validar estructura
find Documents/ -type f -name "*.md" | sort

# Verificar enlaces rotos (requiere markdown-link-check)
npx markdown-link-check README.md

# Verificar pipeline
make validate
make validate-ingest

# Verificar notebooks
jupyter nbconvert --to notebook --execute notebooks/01_silver_dataset_analysis.ipynb --output /tmp/test.ipynb

# Verificar git status
git status
git diff --stat
```

### C. Template de PR

```markdown
## 📋 Refactorización de Documentación

### Resumen
Reorganización completa de documentación dispersa en estructura categorizada, archivo de temporales y actualización de README.md unificado.

### Cambios principales
- ✅ Creada estructura `Documents/{Functional,Technical,Architecture,Operations,References}`
- ✅ Movidos 30 archivos .md a categorías apropiadas
- ✅ Consolidados duplicados `Ontologia/` + `Ontology/`
- ✅ Archivados 19 `.DS_Store` y logs temporales en `Deprecated/`
- ✅ Actualizado `README.md` con arquitectura Mermaid y enlaces
- ✅ Creados 7 documentos nuevos (architecture-overview.md, etc.)

### Impacto en código
- ❌ **Cero cambios en `src/`** (código fuente intacto)
- ❌ **Cero cambios en `data/`, `models/`, `artifacts/`**
- ✅ Actualizados enlaces en `README.md`
- ✅ Actualizado `.gitignore` (ignorar .DS_Store)

### Testing
- [x] `make validate` pasa
- [x] `make validate-ingest` pasa
- [x] `make all_once` completa sin errores
- [x] Notebooks abren sin errores
- [x] Enlaces en README.md válidos

### Checklist
- [x] README.md actualizado
- [x] Documents/ sin redundancias
- [x] Deprecated/ con INDEX.md
- [x] Todas las pruebas pasan
- [x] Diagramas Mermaid renderizan
- [x] .gitignore actualizado

### Archivos movidos: 42
Ver `PLAN.md` sección "Tabla de Movimientos Planeados" para detalle completo.
```

---

**FIN DEL PLAN (DRY-RUN)**

🔄 **Esperando confirmación para proceder** con la aplicación de cambios.
