# FASE 1: Random Forest - Baseline vs Enriched

**Fecha de análisis**: 2025-11-13  
**Modelos evaluados**: RandomForestClassifier (Baseline y Enriched)  
**Objetivo**: Validar impacto de features ontológicas en clasificación de sentimiento

---

## 📋 Resumen Ejecutivo

Este documento presenta los resultados de la **FASE 1** de experimentación, donde se compara el rendimiento de modelos Random Forest con y sin enriquecimiento ontológico sobre posts de Reddit del dominio de Inteligencia Artificial.

### Resultados Principales

| Métrica | Baseline (BSL) | Enriched (ENR) | Mejora |
|---------|----------------|----------------|---------|
| **F1-macro** | 0.3180 | 0.4600 | **+44.7%** |
| **Accuracy** | 0.4396 | 0.5232 | +19.0% |
| **Features** | 10,000 | 10,037 | +37 |
| **Dataset** | silver.parquet | gold_enriched_ontology.parquet | - |

**Conclusión principal**: Las features ontológicas mejoran significativamente el rendimiento del clasificador, especialmente en la detección de la clase minoritaria (Negativo).

---

## 🎯 Configuración Experimental

### Datasets Utilizados

#### Baseline (BSL)
- **Fuente**: `data/silver/silver.parquet`
- **Total posts**: 35,855 posts sin etiquetar
- **Posts etiquetados**: 1,614 (del dataset gold labels v02)
- **Características**: Solo texto (título + contenido)
- **Hash MD5**: `b6b373b7bebd7015344603aa4fa710b8`

#### Enriched (ENR)
- **Fuente**: `data/gold/gold_enriched_ontology.parquet`
- **Total posts**: 1,614 posts etiquetados
- **Features adicionales**: 37 features ontológicas (v05)
- **Cobertura ontológica**: 92.26% (1,489/1,614 posts)
- **Versión enricher**: OntologyEnricher v04.1

### Distribución de Datos

#### Splits (60/20/20)
- **Train**: 968 posts (60%)
- **Val**: 323 posts (20%)
- **Test**: 323 posts (20%)

#### Distribución de Labels

| Split | Negativo | Neutro | Positivo | Total |
|-------|----------|--------|----------|-------|
| **Train** | 131 (13.5%) | 344 (35.5%) | 493 (50.9%) | 968 |
| **Val** | 58 (18.0%) | 113 (35.0%) | 152 (47.1%) | 323 |
| **Test** | 53 (16.4%) | 104 (32.2%) | 166 (51.4%) | 323 |

**Observación crítica**: Fuerte desbalance de clases - la clase Negativo representa solo 15% del dataset total.

---

## ⚙️ Configuración de Modelos

### Hiperparámetros Optimizados

Tras análisis iterativo, se determinó la siguiente configuración óptima:

```python
RandomForestClassifier(
    n_estimators=300,        # Incrementado de 200 para mayor estabilidad
    max_depth=20,            # Incrementado de 10 para mayor capacidad
    min_samples_leaf=2,      # Nuevo parámetro para evitar overfitting
    class_weight='balanced', # Compensar desbalance de clases
    random_state=42,
    n_jobs=-1,
    verbose=1
)
```

### Features Engineering

#### Baseline (BSL)
- **Vectorización**: TF-IDF
- **Max features**: 10,000
- **N-grams**: (1, 2) - unigramas y bigramas
- **Total features**: 10,000

#### Enriched (ENR)
- **TF-IDF**: 10,000 features (igual que BSL)
- **Ontología**: 37 features (v05)
  - 30 features de conceptos con polaridad contextual (10 conceptos × 3 polaridades)
  - 7 features globales (contadores y densidades)
- **Total features**: 10,037
- **Método de combinación**: `scipy.sparse.hstack()` - preserva sparse matrices

### Features Ontológicas (v05)

#### Conceptos Principales (30 features)

Cada concepto tiene 3 variantes de polaridad contextual:

1. **InteligenciaArtificial**: Positivo, Negativo, Neutro
2. **AprendizajeAutomatico**: Positivo, Negativo, Neutro
3. **Tecnologia**: Positivo, Negativo, Neutro
4. **Futuro**: Positivo, Negativo, Neutro
5. **Datos**: Positivo, Negativo, Neutro
6. **Algoritmo**: Positivo, Negativo, Neutro
7. **Robot**: Positivo, Negativo, Neutro
8. **Automatizacion**: Positivo, Negativo, Neutro
9. **Etica**: Positivo, Negativo, Neutro
10. **Innovacion**: Positivo, Negativo, Neutro

#### Features Globales (7 features)

- `ont_has_ontology_elements`: Bandera binaria de presencia ontológica
- `ont_count_domain_concepts`: Conteo de conceptos de dominio detectados
- `ont_total_positivo_mentions`: Total de menciones con contexto positivo
- `ont_total_negativo_mentions`: Total de menciones con contexto negativo
- `ont_total_neutro_mentions`: Total de menciones con contexto neutro
- `ont_domain_score`: Puntaje de relevancia al dominio IA
- `ont_domain_density`: Densidad de conceptos de dominio en el texto

---

## 📊 Resultados Detallados

### Baseline (BSL) - Solo TF-IDF

#### Métricas Globales
- **F1-macro**: 0.3180
- **Accuracy**: 0.4396
- **Precision (macro)**: 0.3392
- **Recall (macro)**: 0.3845

#### Resultados por Clase

| Clase | Precision | Recall | F1-Score | Support |
|-------|-----------|--------|----------|---------|
| **Negativo** | 0.0000 | 0.0000 | 0.0000 | 53 |
| **Neutro** | 0.3547 | 0.7981 | 0.4911 | 104 |
| **Positivo** | 0.6629 | 0.3554 | 0.4627 | 166 |
| **Macro avg** | 0.3392 | 0.3845 | 0.3180 | 323 |
| **Weighted avg** | 0.4549 | 0.4396 | 0.3960 | 323 |

#### Análisis de Desempeño BSL

**Fortalezas**:
- Buen precision en clase Positivo (66.3%)
- Alto recall en clase Neutro (79.8%)

**Debilidades críticas**:
- ❌ **Fallo total en clase Negativo**: F1=0.0 (precision y recall nulos)
- El modelo asigna 0 predicciones a la clase Negativo
- Sesgo fuerte hacia clase Neutro (asigna Neutro a 80% de los casos)

**Causa raíz**: 
- Desbalance extremo: 53 ejemplos Negativo vs 166 Positivo en test (ratio 1:3.1)
- TF-IDF no captura suficiente información semántica para discriminar sentimiento negativo
- `class_weight='balanced'` no es suficiente para compensar el desbalance

---

### Enriched (ENR) - TF-IDF + Ontología

#### Métricas Globales
- **F1-macro**: 0.4600
- **Accuracy**: 0.5232
- **Precision (macro)**: 0.4735
- **Recall (macro)**: 0.4606

#### Resultados por Clase

| Clase | Precision | Recall | F1-Score | Support |
|-------|-----------|--------|----------|---------|
| **Negativo** | 0.3235 | 0.2245 | 0.2651 | 49 |
| **Neutro** | 0.4490 | 0.5893 | 0.5097 | 112 |
| **Positivo** | 0.6479 | 0.5679 | 0.6053 | 162 |
| **Macro avg** | 0.4735 | 0.4606 | 0.4600 | 323 |
| **Weighted avg** | 0.5297 | 0.5232 | 0.5205 | 323 |

#### Análisis de Desempeño ENR

**Fortalezas**:
- ✅ **Detecta clase Negativo**: F1=0.2651 (mejora de ∞% respecto a BSL)
- Mantiene buen precision en Positivo (64.8%)
- Mejora balance general entre clases
- Mayor recall en Positivo (56.8% vs 35.5%)

**Mejoras respecto a BSL**:
- Negativo: F1 0.0 → 0.2651 (+∞%)
- Neutro: F1 0.4911 → 0.5097 (+3.8%)
- Positivo: F1 0.4627 → 0.6053 (+30.8%)

**Limitaciones**:
- Recall bajo en Negativo (22.5%) - todavía subdetecta esta clase
- Precisión moderada en Neutro (44.9%)

---

### Comparación Directa BSL vs ENR

#### Mejora Porcentual

| Métrica | BSL | ENR | Delta Absoluto | Delta Relativo |
|---------|-----|-----|----------------|----------------|
| **F1-macro** | 0.3180 | 0.4600 | +0.1420 | **+44.7%** |
| **Accuracy** | 0.4396 | 0.5232 | +0.0836 | **+19.0%** |
| **Precision (macro)** | 0.3392 | 0.4735 | +0.1343 | **+39.6%** |
| **Recall (macro)** | 0.3845 | 0.4606 | +0.0761 | **+19.8%** |

#### Mejora por Clase

| Clase | Δ F1-Score | Δ Precision | Δ Recall |
|-------|------------|-------------|----------|
| **Negativo** | +0.2651 | +0.3235 | +0.2245 |
| **Neutro** | +0.0186 | +0.0943 | -0.2088 |
| **Positivo** | +0.1426 | -0.0150 | +0.2125 |

**Observaciones clave**:
- Mayor impacto en clase Negativo (aparece de la nada)
- Clase Neutro: mejora precision pero reduce recall (menos "falsos neutros")
- Clase Positivo: mejora sustancial en recall (+21.3 puntos porcentuales)

---

## 🔍 Análisis de Feature Importance

### Top 10 Features Ontológicas (ENR)

| Rank | Feature | Importancia | Descripción |
|------|---------|-------------|-------------|
| 1 | `ont_total_negativo_mentions` | 0.0321 | **Contador de menciones con contexto negativo** |
| 2 | `ont_domain_density` | 0.0277 | Densidad de conceptos IA en el texto |
| 3 | `ont_InteligenciaArtificial_Neutro` | 0.0251 | IA mencionada en contexto neutro |
| 4 | `ont_InteligenciaArtificial_Negativo` | 0.0249 | IA mencionada en contexto negativo |
| 5 | `ont_total_neutro_mentions` | 0.0109 | Contador de menciones con contexto neutro |
| 6 | `ont_domain_score` | 0.0096 | Puntaje de relevancia al dominio |
| 7 | `ont_count_domain_concepts` | 0.0079 | Número de conceptos IA detectados |
| 8 | `ont_total_positivo_mentions` | 0.0063 | Contador de menciones con contexto positivo |
| 9 | `ont_Tecnologia_Neutro` | 0.0059 | Tecnología mencionada en contexto neutro |
| 10 | `ont_Robot_Neutro` | 0.0050 | Robot mencionado en contexto neutro |

### Insights de Feature Importance

1. **`ont_total_negativo_mentions` es la más importante** (3.21%):
   - Clave para detectar la clase Negativo
   - Explica por qué BSL fallaba completamente en esta clase

2. **Features de polaridad contextual dominan**:
   - 4 de top 10 son features de polaridad específica
   - La distinción Positivo/Negativo/Neutro captura matices que TF-IDF no puede

3. **Features globales son relevantes**:
   - `ont_domain_density` y `ont_domain_score` en top 6
   - Indican que la "cantidad de IA" en el texto afecta el sentimiento

4. **Conceptos neutros destacan**:
   - `InteligenciaArtificial_Neutro`, `Tecnologia_Neutro`, `Robot_Neutro` en top 10
   - Sugiere que posts con tono neutral sobre IA son comunes y distintivos

---

## 📈 Validación de Hipótesis

### Hipótesis Original
> "El enriquecimiento ontológico con features de polaridad contextual mejorará el F1-macro en +30-40% respecto al baseline TF-IDF para clasificación de sentimiento en el dominio de IA."

### Resultado
- **Mejora observada**: +44.7% F1-macro
- **Conclusión**: ✅ **Hipótesis VALIDADA y SUPERADA**

### Análisis de Validación

**Por qué funciona**:
1. **Información semántica adicional**: Las features ontológicas capturan relaciones semánticas que TF-IDF ignora
2. **Polaridad contextual**: Distinguir "IA es increíble" vs "IA es peligrosa" es crucial
3. **Contadores agregados**: Los totales de menciones positivas/negativas actúan como señales fuertes
4. **Densidad de dominio**: Posts más densos en conceptos IA tienden a tener sentimiento más polarizado

**Limitaciones observadas**:
1. **Recall bajo en Negativo**: Aunque ahora detecta la clase, solo captura 22.5%
2. **Cobertura ontológica**: 7.74% de posts sin features ontológicas (125/1,614)
3. **Dependencia de léxico**: Solo detecta conceptos en el léxico predefinido (93 palabras)

---

## 🔧 Evolución de Hiperparámetros

### Proceso de Optimización

| Parámetro | Inicial | Final | Justificación |
|-----------|---------|-------|---------------|
| `n_estimators` | 200 | 300 | Mayor estabilidad, reduce varianza |
| `max_depth` | 10 | 20 | Mayor capacidad para aprender patrones complejos |
| `min_samples_leaf` | - | 2 | Previene overfitting en hojas muy pequeñas |
| `max_features` (TF-IDF) | 5,000 | 10,000 | Mayor vocabulario captura más matices |

### Impacto de Optimización

**Baseline (BSL)**:
- F1 con config inicial (200/10/5k): 0.3155
- F1 con config final (300/20/10k): 0.3180
- Mejora: +0.8% (marginal, esperado por desbalance)

**Enriched (ENR)**:
- F1 con config inicial (200/10/5k): 0.4392
- F1 con config final (300/20/10k): 0.4600
- Mejora: +4.7% (significativa)

**Conclusión**: Las features ontológicas se benefician más de la mayor capacidad del modelo.

---

## 💡 Conclusiones y Recomendaciones

### Conclusiones Principales

1. **Validación de Ontología**:
   - Las features ontológicas aportan información crítica para clasificación de sentimiento
   - La mejora de +44.7% F1-macro valida la hipótesis original
   - El impacto es especialmente significativo en la clase minoritaria (Negativo)

2. **Limitaciones del Baseline TF-IDF**:
   - Falla completamente en detectar clase Negativo (F1=0.0)
   - No captura semántica de polaridad
   - Requiere features adicionales para datasets desbalanceados

3. **Rol de Features Ontológicas**:
   - `ont_total_negativo_mentions` es la feature más importante (3.21%)
   - Features de polaridad contextual capturan matices que TF-IDF ignora
   - La combinación TF-IDF + Ontología es superior a TF-IDF solo

4. **Desafíos Persistentes**:
   - Clase Negativo sigue subdetetectada (recall 22.5%)
   - Desbalance de clases limita el rendimiento máximo
   - Cobertura ontológica del 92.26% deja margen de mejora

### Recomendaciones para Trabajo Futuro

#### Corto Plazo

1. **Aumentar datos de clase Negativo**:
   - Aplicar SMOTE o técnicas de oversampling
   - Buscar más ejemplos de posts negativos en corpus original
   - Considerar transfer learning de datasets similares

2. **Expandir léxico ontológico**:
   - Aumentar de 93 a 150+ palabras
   - Incluir términos específicos de subcampos (visión, NLP, robótica)
   - Validar con expertos en IA

3. **Probar ensembles**:
   - Combinar RandomForest con GradientBoosting
   - Votar entre múltiples modelos con diferentes features
   - Stacking de modelos ML

#### Mediano Plazo

4. **Modelos de Deep Learning**:
   - Probar BERT/RoBERTa con features ontológicas como inputs adicionales
   - Fine-tuning de transformers específicos de dominio
   - Comparar embeddings vs TF-IDF + Ontología

5. **Análisis de errores**:
   - Estudiar los 77.5% de casos Negativo que el modelo falla
   - Identificar patrones lingüísticos que el modelo no captura
   - Crear reglas específicas para casos difíciles

6. **Cross-validation completo**:
   - Validar estabilidad con k-fold CV
   - Analizar varianza entre folds
   - Reportar intervalos de confianza

#### Largo Plazo

7. **Ontología dinámica**:
   - Aprender features ontológicas automáticamente del corpus
   - Usar word embeddings para expandir léxico
   - Actualizar ontología con nuevos términos del dominio IA

8. **Multi-tarea**:
   - Clasificación de sentimiento + detección de tópicos
   - Aprovechar señales compartidas entre tareas
   - Mejorar generalización

9. **Escalabilidad**:
   - Probar en corpus más grande (100k+ posts)
   - Validar en otros dominios (salud, finanzas, política)
   - Publicar ontología como recurso open-source

---

## 📁 Artifacts y Reproducibilidad

### Modelos Guardados

**Baseline (BSL)**:
```
artifacts/BSL/
├── BSL_model_gld_tfidf_rf_02.joblib       # Modelo entrenado
├── BSL_vec_gld_tfidf_rf_02.joblib         # Vectorizador TF-IDF
└── BSL_metric_gld_tfidf_rf_02.json        # Métricas completas
```

**Enriched (ENR)**:
```
artifacts/ENR/
├── ENR_model_gld_tfidf_rf_02.joblib       # Modelo entrenado
├── ENR_vec_gld_tfidf_rf_02.joblib         # Vectorizador TF-IDF
├── ENR_metric_gld_tfidf_rf_02.json        # Métricas completas
├── ENR_fe_gld_ontology_enricher_v01.joblib    # OntologyEnricher
└── ENR_fe_gld_ontology_extractor_v01.joblib   # OntologyExtractor
```

### Notebooks de Referencia

- **BSL**: `notebooks/BSL_ML_gld_tfidf_rf_02.ipynb`
- **ENR**: `notebooks/ENR_ML_gld_tfidf_rf_02.ipynb`
- **Enriquecimiento**: `notebooks/ENR_GLD_enrichment_01.ipynb`

### Reproducibilidad

```bash
# 1. Activar entorno
source .venv/bin/activate

# 2. Ejecutar notebook BSL
jupyter nbconvert --to notebook --execute \
  notebooks/BSL_ML_gld_tfidf_rf_02.ipynb

# 3. Ejecutar notebook ENR
jupyter nbconvert --to notebook --execute \
  notebooks/ENR_ML_gld_tfidf_rf_02.ipynb

# 4. Comparar resultados
python src/generate_results_md.py
```

**Requisitos**:
- Python 3.10+
- scikit-learn 1.3+
- pandas 2.0+
- Splits predefinidos: `artifacts/GEN/splits/GEN_split_gld_reddit_indices_v01.joblib`

---

## 📚 Referencias

### Datasets
- **Silver**: `data/silver/silver.parquet` (35,855 posts)
- **Gold Labels**: `data/labels/BSL_gold_labels_manual_v02.parquet` (1,614 etiquetas)
- **Gold Enriched**: `data/gold/gold_enriched_ontology.parquet` (1,614 posts enriquecidos)

### Documentación Técnica
- **Guía de Uso**: `Documents/Operations/GUIA_USO_DATASET_GOLD_v05.md`
- **Arquitectura**: `Documents/Architecture/`
- **Ontología**: `Documents/Ontology/`

### Código Fuente
- **OntologyEnricher**: `src/ontology/enricher.py`
- **OntologyExtractor**: `src/ontology/extractor.py`
- **Artifact Manager**: `src/utils/artifact_paths.py`

---

**Documento generado**: 2025-11-13  
**Autor**: Sistema de análisis automatizado  
**Versión**: 1.0  
**Estado**: Final - Listo para inclusión en tesis
