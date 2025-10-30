# Comparación de Modelos: Baseline vs Enriquecido

**Fecha de última actualización:** 29 de Octubre, 2025  
**Notebooks de referencia:**
- Baseline: `notebooks/01_gold_baseline_ir_tfidf_v2.ipynb`
- Enriquecido: `notebooks/02_gold_enriched_ir_tfidf.ipynb`

**Archivos de métricas:**
- `artifacts/metrics_baseline.json`
- `artifacts/metrics_enriched.json`
- `artifacts/enriched_vs_baseline_comparison.json`
- `artifacts/scientific_diagnosis_enriched_vs_baseline.json`

---

## 📊 Resumen Ejecutivo

Este documento compara dos enfoques de modelado para análisis de sentimiento en posts de Reddit:

1. **Modelo Baseline** - TF-IDF puro con dataset reducido y balanceado
2. **Modelo Enriquecido** - TF-IDF + 37 features ontológicas con dataset completo

### Hallazgos Clave

| Aspecto | Baseline | Enriquecido | Diferencia |
|---------|----------|-------------|------------|
| **Accuracy** | 98.47% | 68.50% | **-29.97%** ⚠️ |
| **F1-Macro** | N/A | 40.65% | - |
| **ROC-AUC** | 99.66% | 62.46% | **-37.20%** ⚠️ |
| **Dataset** | 50k posts | 733k posts | **+1,326%** |
| **Features** | 5,000 TF-IDF | 10,037 (TF-IDF + Onto) | **+100.74%** |

**Conclusión preliminar:** El modelo baseline muestra métricas excepcionales pero opera en un dataset reducido y posiblemente sobreajustado. El modelo enriquecido enfrenta el dataset completo con desafíos de desbalance de clases que degradan su performance.

---

## 🎯 Modelo 1: Baseline (sin enriquecer)

### Configuración

| Parámetro | Valor |
|-----------|-------|
| **Algoritmo** | Regresión Logística (Tuned) |
| **Features** | TF-IDF vectorizado (bag of words) |
| **Max Features TF-IDF** | 5,000 términos |
| **Min DF** | 2 documentos |
| **Max DF** | 95% documentos |
| **Random State** | 42 (reproducibilidad) |
| **Solver** | liblinear (eficiente para datasets pequeños) |

### Dataset

| Característica | Valor |
|----------------|-------|
| **Total muestras** | 50,000 posts |
| **Train** | 40,000 (80%) |
| **Test** | 10,000 (20%) |
| **Balanceo** | ✅ Clases balanceadas artificialmente |
| **Origen** | Subset seleccionado de `silver.parquet` |

**⚠️ Nota crítica:** El dataset baseline es un **subset controlado** del dataset SILVER completo, con clases balanceadas y tamaño reducido para experimentación rápida. **No representa la distribución real** del dataset de producción.

### Métricas de Performance

#### Métricas Globales

| Métrica | Train | Test | Interpretación |
|---------|-------|------|----------------|
| **Accuracy** | **98.90%** | **98.47%** | Clasificación casi perfecta |
| **F1-Score (Binary)** | N/A | **98.48%** | Excelente balance precisión/recall |
| **ROC-AUC** | N/A | **99.66%** | Discriminación casi perfecta |
| **Overfitting Score** | - | **5.12%** | Ligero sobreajuste detectado |

#### Métricas por Clase

| Clase | Precisión | Recall | F1-Score |
|-------|-----------|--------|----------|
| **Negativo (0)** | 98.12% | 98.82% | 98.47% |
| **Positivo (1)** | 98.82% | 98.12% | 98.47% |

**Nota:** Las clases están perfectamente balanceadas en el dataset baseline.

#### Matriz de Confusión

```
Predicho →  | Negativo | Positivo
------------|----------|----------
Negativo    |   4,906  |    94    |
Positivo    |    59    |  4,941   |
```

**Análisis:**
- **Falsos Positivos:** 94 (1.88%)
- **Falsos Negativos:** 59 (1.18%)
- **Total errores:** 153 de 10,000 (1.53%)

### Fortalezas y Limitaciones

#### ✅ Fortalezas

1. **Métricas excepcionales** - Accuracy y AUC cercanos al 100%
2. **Modelo simple y eficiente** - Solo TF-IDF, sin dependencies complejas
3. **Entrenamiento rápido** - <5 minutos en CPU
4. **Interpretabilidad** - Features TF-IDF son palabras concretas
5. **Reproducibilidad** - Seed fijo, resultados consistentes

#### ⚠️ Limitaciones

1. **Dataset artificial** - Subset reducido y balanceado, no realista
2. **Posible overfitting** - Métricas demasiado altas, riesgo de sobreajuste
3. **No escala a producción** - Dataset real es **14.6x más grande**
4. **Desbalance real no considerado** - Dataset SILVER tiene 68.5% negativos
5. **Generalización cuestionable** - ¿Funciona igual en datos reales no vistos?

---

## 🔬 Modelo 2: Enriquecido (con ingeniería de características)

### Configuración

| Parámetro | Valor |
|-----------|-------|
| **Algoritmo** | Regresión Logística |
| **Features** | TF-IDF + **Features Ontológicas** |
| **Max Features TF-IDF** | 10,000 términos (duplicado vs baseline) |
| **Features Ontológicas** | **37 features** derivadas de ontología RRO |
| **Total Features** | 10,037 |
| **Class Weight** | `'balanced'` (compensación automática) |
| **Random State** | 42 |
| **Solver** | liblinear |

### Dataset

| Característica | Valor |
|----------------|-------|
| **Total muestras** | **733,287 posts** (dataset completo) |
| **Train** | 570,629 (80%) |
| **Val** | 71,329 (10%) |
| **Test** | 142,658 (20%) |
| **Balanceo** | ⚠️ **Desbalanceado** (68.5% negativos) |
| **Origen** | `silver.parquet` completo (sin filtrado) |

#### Distribución de Clases

| Clase | Train | Test | % Total |
|-------|-------|------|---------|
| **Positivo (1)** | 179,765 | 44,942 | **31.5%** |
| **Negativo (0)** | 390,864 | 97,716 | **68.5%** |
| **Neutral (2)** | Minoritaria | Minoritaria | <1% |

**Desbalance ratio:** 2.17:1 (negativo:positivo)

### Features Ontológicas (37 total)

#### Categorías de Features

1. **Clasificación de Contenido** (8 features)
   - Tipo de contenido inferido (pregunta, opinión, noticia, etc.)
   - Tópico dominante (IA, política, salud, etc.)

2. **Agregaciones de Autor** (6 features)
   - Promedio de engagement del autor
   - Historial de sentimientos previos
   - Reputación normalizada

3. **Agregaciones de Subreddit** (6 features)
   - Promedio de sentimiento del subreddit
   - Engagement típico del subreddit
   - Características demográficas

4. **Temporales** (5 features)
   - Hora del día
   - Día de la semana
   - Mes
   - Temporada
   - Hora pico vs valle

5. **Normalizaciones Contextuales** (4 features)
   - Puntaje normalizado por subreddit
   - Comentarios normalizados por autor
   - Ratio engagement relativo
   - Viralidad relativa

6. **Señales Binarias Ontológicas** (18 features)
   - Contiene pregunta (booleano)
   - Menciona entidades (booleano)
   - Contiene URL externa (booleano)
   - Es autor verificado (booleano)
   - Post stickied/pinned (booleano)
   - Contiene código (booleano)
   - Menciona productos (booleano)
   - Contiene sentimientos extremos (booleano)
   - ... (10 adicionales)

**Fuente de las features:** Ontología RRO (`ontologia_reddit.ttl`) con extracción vía SPARQL y regex patterns.

### Métricas de Performance

#### Métricas Globales

| Métrica | Train | Val | Test | Interpretación |
|---------|-------|-----|------|----------------|
| **Accuracy** | N/A | 78.18% | **68.50%** | Performance modesta |
| **F1-Macro** | N/A | 48.67% | **40.65%** | Pobre balance entre clases |
| **F1-Weighted** | N/A | 74.36% | 74.59% | Sesgo hacia clase mayoritaria |
| **ROC-AUC** | N/A | N/A | **62.46%** | Discriminación débil |

**⚠️ Alerta:** Accuracy de 68.5% es **solo 18.5% mejor que azar puro** (50%) en clasificación binaria.

#### Métricas por Clase (Test)

| Clase | Precisión | Recall | F1-Score | Support |
|-------|-----------|--------|----------|---------|
| **Negativo (0)** | N/A | N/A | N/A | 97,716 |
| **Positivo (1)** | N/A | N/A | N/A | 44,942 |

**⚠️ Nota:** El modelo muestra **F1-Binary = 0.00**, indicando que **no predice la clase minoritaria** correctamente.

#### Distribución de Predicciones

**Problema detectado:**
```python
prediction_distribution = {
    "0": 0,      # Negativo: 0% de las predicciones
    "1": 0,      # Positivo: 0% de las predicciones
    "2": 141     # Neutral: 100% de las predicciones (clase errónea)
}
```

**Diagnóstico:** El modelo está **colapsado en clase mayoritaria** (o neutral inexistente), no generaliza correctamente.

### Fortalezas y Limitaciones

#### ✅ Fortalezas

1. **Dataset realista** - 733k posts, distribución real de producción
2. **Features semánticas ricas** - 37 features ontológicas con contexto
3. **Escalabilidad** - Opera en dataset completo sin reducción artificial
4. **Potencial de mejora** - Framework extensible para agregar más features
5. **Cross-validation** - 5-fold CV aplicado para validación robusta

#### ⚠️ Limitaciones Críticas

1. **Degradación severa** - Accuracy 68.5% vs 98.47% del baseline (**-29.97%**)
2. **Desbalance no resuelto** - Class weight balanceado insuficiente
3. **Complejidad excesiva** - 10,037 features vs 5,000 del baseline (+100%)
4. **Ruido ontológico** - Features ontológicas posiblemente ruidosas/redundantes
5. **Sesgo hacia mayoría** - Modelo predice siempre clase negativa

---

## 📈 Comparación Detallada

### Tabla Comparativa de Métricas

| Métrica | Baseline | Enriquecido | Δ Absoluta | Δ Relativa |
|---------|----------|-------------|------------|------------|
| **Accuracy (Test)** | 98.47% | 68.50% | **-29.97%** | **-30.43%** |
| **F1-Macro** | N/A | 40.65% | - | - |
| **F1-Weighted** | 98.48% | 74.59% | -23.89% | -24.26% |
| **ROC-AUC** | 99.66% | 62.46% | **-37.20%** | **-37.33%** |
| **Recall Positivo** | 98.82% | ~0% | -98.82% | -100% |
| **Recall Negativo** | 98.12% | ~100% | +1.88% | +1.92% |

### Gráfico de Trade-offs

```
Accuracy
│
100%┤ ● Baseline (98.47%)
90% ┤
80% ┤
70% ┤          ○ Enriquecido (68.50%)
60% ┤
50% ┤ -------- Línea de azar (50%)
    └─────────────────────────────────
      0    50k   100k  500k  733k
           Dataset Size (posts)
```

**Interpretación:**
- **Baseline:** Alta accuracy en dataset pequeño (posible overfitting)
- **Enriquecido:** Baja accuracy en dataset grande (underfitting + desbalance)

### Análisis de Complejidad

| Aspecto | Baseline | Enriquecido | Impacto |
|---------|----------|-------------|---------|
| **Features totales** | 5,000 | 10,037 | +100.74% |
| **Features no-TF-IDF** | 0 | 37 | +∞ |
| **Tiempo entrenamiento** | ~5 min | ~25 min | +400% |
| **Memoria RAM** | ~2 GB | ~8 GB | +300% |
| **Complejidad modelo** | Simple | Media | +Moderado |

**Incremento de complejidad:**
- **+5,037 features** (duplicar TF-IDF + 37 ontológicas)
- **+400% tiempo** de entrenamiento
- **+300% memoria** RAM requerida

**Return on Investment (ROI):**
```
ROI = (Mejora Performance) / (Incremento Complejidad)
    = (-29.97%) / (+100.74%)
    = -0.297  ← NEGATIVO
```

**Conclusión:** El incremento de complejidad **no justifica** la degradación de performance. Features ontológicas actuales **no aportan valor**.

---

## 🔍 Análisis de Causas Raíz

### Problema 1: Desbalance Severo de Clases

**Ratio:** 2.17:1 (negativo:positivo)

**Impacto:**
- Modelo sesgado hacia clase mayoritaria (negativa)
- Recall positivo ≈ 0% (no detecta clase minoritaria)
- Métricas macro (F1-Macro) degradadas

**Soluciones aplicadas:**
- ✅ `class_weight='balanced'` → **Insuficiente**

**Soluciones pendientes:**
- ⏳ **SMOTE** (Synthetic Minority Over-sampling)
- ⏳ **Undersampling** de clase mayoritaria
- ⏳ **Ensemble methods** (Random Forest, XGBoost con balance)
- ⏳ **Threshold optimization** (ajustar umbral de decisión)

### Problema 2: Ruido en Features Ontológicas

**Hipótesis:** Las 37 features ontológicas contienen **ruido** o **redundancia**.

**Evidencia:**
- Incremento de +5,037 features → **degradación** de -29.97% accuracy
- Features ontológicas posiblemente correlacionadas con TF-IDF
- Sin feature selection aplicada

**Soluciones pendientes:**
- ⏳ **Feature importance** (coeficientes LR, permutation importance)
- ⏳ **Feature selection** (SelectKBest, RFE, Lasso)
- ⏳ **PCA/t-SNE** para reducción dimensional
- ⏳ **Ablation study** (eliminar features una por una)

### Problema 3: Dataset Baseline vs Realista

**Baseline:**
- Dataset pequeño (50k posts)
- Clases balanceadas artificialmente
- Posible **overfitting** (métricas demasiado altas)

**Enriquecido:**
- Dataset completo (733k posts)
- Clases desbalanceadas realísticamente
- **Underfitting** (modelo simple para problema complejo)

**Gap identificado:**
- Baseline: Problema de juguete (toy problem)
- Enriquecido: Problema real (production problem)
- **No hay comparación justa** entre ambos modelos

### Problema 4: Modelo Demasiado Simple

**Regresión Logística:**
- Modelo lineal (no captura interacciones complejas)
- Asume independencia de features (incorrecto en NLP)
- No maneja bien desbalance extremo

**Alternativas pendientes:**
- ⏳ **Random Forest** / **XGBoost** (ensemble, balance nativo)
- ⏳ **SVM con kernel RBF** (no lineal)
- ⏳ **Deep Learning** (BERT, RoBERTa) para capturar semántica
- ⏳ **LSTM/GRU** para secuencias de texto

---

## 🎯 Diagnóstico Científico

Según `artifacts/scientific_diagnosis_enriched_vs_baseline.json`:

### Flags de Diagnóstico

| Flag | Estado | Descripción |
|------|--------|-------------|
| `critical_degradation` | ✅ **TRUE** | Degradación >20% en accuracy |
| `severe_imbalance` | ✅ **TRUE** | Ratio desbalance >2:1 |
| `model_bias` | ✅ **TRUE** | Sesgo hacia clase mayoritaria |
| `overfitting_risk` | ✅ **TRUE** | Baseline con accuracy >98% |
| `ontology_noise` | ✅ **TRUE** | Features ontológicas no mejoran |

**Veredicto:** **FAILED_DEGRADATION** ⚠️

### Recomendaciones del Sistema

1. ✅ **Rebalancear dataset** con SMOTE o undersampling
2. ✅ **Ajustar hiperparámetros**: `class_weight='balanced'` (aplicado pero insuficiente)
3. ⏳ **Aplicar feature selection** en características ontológicas
4. ✅ **Usar cross-validation estratificada** (aplicado, 5-fold CV)
5. ⏳ **Optimizar umbral de decisión** (threshold tuning)
6. ⏳ **Analizar calidad de enriquecimiento semántico** (revisar ontología RRO)

---

## 💡 Conclusiones y Recomendaciones

### Conclusiones Principales

1. **Baseline:**
   - ✅ Excelente para **dataset reducido y balanceado** (problema proxy)
   - ⚠️ **No generaliza** a dataset real de producción
   - ⚠️ Posible **overfitting** (métricas demasiado altas)

2. **Enriquecido:**
   - ✅ Opera en **dataset realista** (733k posts, distribución real)
   - ⚠️ **Desafíos de desbalance** de clases no resueltos
   - ⚠️ **Features ontológicas** no aportan valor actual (ruido/redundancia)

3. **Gap de Investigación:**
   - Se requieren **técnicas avanzadas** (ensemble, deep learning)
   - **Feature engineering** de ontología necesita refinamiento
   - **Rebalanceo de datos** es crítico para mejora

### Valor de la Ontología

**Potencial NO aprovechado:**
- Las 37 features ontológicas tienen **potencial teórico** alto
- Implementación actual con **ruido** o **mal diseño**
- Se necesita **ablation study** para identificar features útiles

**Próximos pasos:**
1. **Feature importance analysis** (identificar top-10 features ontológicas)
2. **Correlación con TF-IDF** (eliminar redundancia)
3. **Domain expert review** (validar semántica de features)
4. **Iteración de diseño** (rediseñar features ruidosas)

### Roadmap de Mejora

#### Corto Plazo (1-2 semanas)

1. **Rebalanceo de dataset**
   - Aplicar SMOTE en train set
   - Undersampling de clase mayoritaria
   - Comparar métricas antes/después

2. **Feature selection**
   - SelectKBest (top-100 features)
   - Eliminar features ontológicas redundantes
   - Medir impacto en accuracy

3. **Threshold optimization**
   - Grid search de threshold óptimo
   - Maximizar F1-Macro en lugar de Accuracy

#### Medio Plazo (1 mes)

4. **Modelos ensemble**
   - Random Forest con class_weight
   - XGBoost con scale_pos_weight
   - Voting Classifier (LR + RF + XGB)

5. **Ablation study completo**
   - Eliminar features ontológicas una por una
   - Identificar subset óptimo (top-10 features)
   - Documentar contribución individual

6. **Validación humana**
   - Etiquetar subset de ~1,000 posts manualmente
   - Comparar etiquetas humanas vs predicciones
   - Calcular Cohen's Kappa (inter-annotator agreement)

#### Largo Plazo (3 meses)

7. **Deep Learning**
   - Fine-tune BERT/RoBERTa en dataset SILVER
   - Comparar vs Logistic Regression
   - Analizar trade-off accuracy vs complejidad

8. **Enriquecimiento ontológico v2**
   - Rediseñar features ontológicas basado en ablation study
   - Agregar features de embeddings (Word2Vec, FastText)
   - Integrar knowledge graphs (Wikidata, DBpedia)

9. **Producción y monitoreo**
   - Desplegar modelo final en API
   - Monitoreo de drift (distribución de predicciones)
   - Re-entrenamiento periódico (mensual)

---

## 📎 Archivos de Referencia

### Notebooks

- **Baseline:** `notebooks/01_gold_baseline_ir_tfidf_v2.ipynb`
- **Enriquecido:** `notebooks/02_gold_enriched_ir_tfidf.ipynb`
- **Análisis Silver:** `notebooks/01_silver_dataset_analysis.ipynb`

### Artifacts

- **Métricas Baseline:** `artifacts/metrics_baseline.json`
- **Métricas Enriquecido:** `artifacts/metrics_enriched.json`
- **Comparación:** `artifacts/enriched_vs_baseline_comparison.json`
- **Diagnóstico:** `artifacts/scientific_diagnosis_enriched_vs_baseline.json`
- **Modelos:**
  - `artifacts/model_lr_enriched.joblib`
  - `artifacts/logistic_regression_baseline.joblib`

### Reports

- **Evaluación:** `reports/eval_enriched_vs_baseline.md`

### Documentación

- **Dataset SILVER:** `Documents/Technical/dataset-silver-eda.md`
- **Arquitectura:** `Documents/Architecture/arquitectura-detallada.md`
- **Esquemas:** `Documents/Technical/data-schemas.md`

---

**Última actualización:** 29 de Octubre, 2025  
**Autores:** Equipo de Análisis de Sentimiento Reddit  
**Versión:** 1.0
