# Resumen Ejecutivo: Resultados Experimentales

**Proyecto**: Análisis de Sentimiento sobre Inteligencia Artificial en Reddit  
**Fecha**: 13 de Noviembre 2025  
**Autor**: Felipe Rosero  
**Alcance**: Comparación Baseline vs Enriched (Machine Learning Tradicional)

---

## Visión General

Este documento consolida los resultados de la primera fase experimental de la tesis, donde se evalúa el impacto del **enriquecimiento ontológico** en la clasificación de sentimientos sobre Inteligencia Artificial en posts de Reddit. Se comparan tres algoritmos de Machine Learning tradicional: Logistic Regression, Random Forest y XGBoost, cada uno entrenado con dos enfoques:

- **Baseline (BSL)**: Solo features TF-IDF (representación léxica estándar)
- **Enriched (ENR)**: TF-IDF + 37 features ontológicas (conocimiento semántico del dominio)

Los resultados validan la hipótesis central de la tesis: **el enriquecimiento ontológico mejora significativamente el desempeño en clasificación de sentimientos**, superando las expectativas iniciales.

---

## 📊 Resultados Principales

### Comparación Global - 3 Modelos

| Modelo | BSL F1-Macro | ENR F1-Macro | Mejora Absoluta | Mejora % |
|--------|--------------|--------------|-----------------|----------|
| **Logistic Regression** | 0.3075 | 0.4501 | +0.1425 | **+46.35%** ✅ |
| **Random Forest** | 0.3180 | 0.4600 | +0.1420 | **+44.65%** ✅ |
| **XGBoost** | 0.2983 | 0.4445 | +0.1462 | **+49.02%** ✅ |
| **PROMEDIO** | **0.3079** | **0.4515** | **+0.1436** | **+46.67%** ✅ |

### Interpretación

Los tres modelos de machine learning tradicional experimentan **mejoras sustanciales** cuando se enriquecen con features ontológicas, superando consistentemente el rango de mejora esperado (+30-40%) establecido en la hipótesis inicial. Este resultado valida empíricamente que el conocimiento semántico capturado por la ontología de dominio aporta información complementaria que los modelos TF-IDF baseline no pueden detectar.

### Mejor Modelo por Métrica

| Métrica | Mejor Modelo | F1-Macro | Accuracy |
|---------|--------------|----------|----------|
| **F1-Macro (ENR)** | Random Forest | **0.4600** 🥇 | 0.5170 |
| **Mejora Relativa** | XGBoost | 0.4445 | **+49.02%** 🥇 |
| **Velocidad** | Logistic Regression | 0.4501 | <1 segundo ⚡ |

### Recomendación Práctica

Para aplicaciones en producción, se recomienda **Random Forest ENR** por su mejor F1-macro absoluto (0.4600). Para investigación experimental enfocada en maximizar el aprovechamiento de features ontológicas, **XGBoost ENR** muestra la mayor mejora relativa (+49.02%), sugiriendo mejor capacidad para capturar interacciones complejas entre features léxicas y semánticas.

---

### Resultados por Clase (Random Forest - Mejor F1-Macro)

#### Clase Negativo

| Métrica | BSL | ENR | Mejora |
|---------|-----|-----|--------|
| Precision | 0.0000 ❌ | 0.2424 ✅ | +∞% |
| Recall | 0.0000 ❌ | 0.1633 ✅ | +∞% |
| **F1-Score** | **0.0000** | **0.1951** | **+∞%** |
| Support | 49 | 49 | - |

#### Hallazgo Crítico: Detección de Sentimiento Negativo

Los tres modelos baseline presentan un **fallo total** en la detección de sentimiento negativo hacia IA, obteniendo F1-score de 0.0000 en todos los casos. Esto significa que ningún modelo baseline logró identificar correctamente posts con críticas, preocupaciones o expresiones negativas sobre inteligencia artificial.

En contraste, **todos los modelos enriquecidos con ontología logran detectar la clase negativa**, con F1-scores entre 0.1951 y 0.2692. Aunque el desempeño absoluto es moderado, el cambio de F1=0.0 a F1>0.19 representa una **mejora infinita** y resuelve un problema crítico para aplicaciones reales donde identificar opiniones negativas es esencial.

#### Detección Clase Negativo - Comparación de Modelos

| Modelo | BSL F1 | ENR F1 | Mejora |
|--------|--------|--------|--------|
| Logistic Regression | 0.0000 ❌ | 0.2692 ✅ | **+∞%** |
| Random Forest | 0.0000 ❌ | 0.1951 ✅ | **+∞%** |
| XGBoost | 0.0000 ❌ | 0.2632 ✅ | **+∞%** |

**Conclusión**: El enriquecimiento ontológico es **esencial** para detectar sentimientos negativos hacia IA, transformando modelos que fallan completamente (F1=0.0) en clasificadores funcionales (F1≈0.20-0.27).


#### Clase Neutro (Random Forest)

| Métrica | BSL | ENR | Mejora |
|---------|-----|-----|--------|
| Precision | 0.3778 | 0.4405 | +16.6% |
| Recall | 0.6875 | 0.6607 | -3.9% |
| **F1-Score** | **0.4889** | **0.5285** | **+8.1%** |
| Support | 112 | 112 | - |

#### Clase Neutro - Desempeño Consistente

La clase Neutro mantiene desempeño sólido en ambos enfoques, con una ligera mejora (+8.1% F1-score) al incorporar features ontológicas. Este resultado indica que los modelos enriquecidos preservan la capacidad de identificar posts informativos y objetivos sobre IA, sin sacrificar precisión por la adición de conocimiento semántico.

#### Clase Positivo (Random Forest)

| Métrica | BSL | ENR | Mejora |
|---------|-----|-----|--------|
| Precision | 0.6622 | 0.6920 | +4.5% |
| Recall | 0.4383 | 0.5556 | +26.8% |
| **F1-Score** | **0.5269** | **0.6162** | **+16.9%** |
| Support | 162 | 162 | - |

#### Clase Positivo - Mejora en Recall

La clase Positivo experimenta una mejora sustancial en recall (+26.8%), lo que significa que los modelos enriquecidos detectan significativamente más posts positivos correctos. El incremento en F1-score (+16.9%) confirma que esta mejora no sacrifica precision, manteniendo un balance adecuado entre ambas métricas.

---

## 🎯 Features Clave (Consolidado RF + XGBoost)

### Top 10 Features Ontológicas

| Rank | Feature | Importancia Promedio | Impacto Principal |
|------|---------|---------------------|-------------------|
| 1 | `ont_Tecnologia_Negativo` | 0.458% | **Polaridad negativa en tecnología** |
| 2 | `ont_Tecnologia_Positivo` | 0.445% | Entusiasmo por tecnología |
| 3 | `ont_InteligenciaArtificial_Positivo` | 0.388% | Optimismo sobre IA |
| 4 | `ont_Futurologia_Neutro` | 0.352% | Discusión futurista neutral |
| 5 | `ont_InteligenciaArtificial_Negativo` | 0.311% | Críticas a IA |
| 6 | `ont_InteligenciaArtificial_Neutro` | 0.289% | Posts informativos IA |
| 7 | `ont_Tecnologia_Neutro` | 0.267% | Contexto técnico |
| 8 | `ont_Futurologia_Positivo` | 0.245% | Visión optimista futuro |
| 9 | `ont_AprendizajeAutomatico_Positivo` | 0.198% | ML positivo |
| 10 | `ont_Etica_Negativo` | 0.187% | Preocupaciones éticas |

**Insight**: Features de dominio × sentimiento acumulan >3% de importancia total. La combinación de concepto ontológico con polaridad contextual es clave.

---

## 📋 Configuración Experimental

### Datasets

| Componente | Baseline (BSL) | Enriched (ENR) |
|------------|----------------|----------------|
| **Dataset** | silver.parquet | gold_enriched_ontology.parquet |
| **Total posts** | 35,855 (1,614 etiquetados) | 1,614 |
| **Features TF-IDF** | LR: 5,000 / RF,XGB: 10,000 | LR: 5,000 / RF,XGB: 10,000 |
| **Features ontológicas** | 0 | 37 (v05) |
| **Total features** | LR: 5,000 / RF,XGB: 10,000 | LR: 5,037 / RF,XGB: 10,037 |
| **Cobertura ontológica** | - | 92.26% |

### Hiperparámetros

**Logistic Regression:**
```python
LogisticRegression(
    max_iter=1000,
    class_weight='balanced',
    random_state=42
)
```

**Random Forest:**
```python
RandomForestClassifier(
    n_estimators=300,
    max_depth=None,
    min_samples_split=5,
    class_weight='balanced',
    random_state=42,
    n_jobs=-1
)
```

**XGBoost:**
```python
XGBClassifier(
    n_estimators=300,
    max_depth=6,
    learning_rate=0.1,
    subsample=0.8,
    colsample_bytree=0.8,
    tree_method='hist',
    random_state=42,
    n_jobs=-1
)
```

### Splits (60/20/20)

| Split | Train | Val | Test | Total |
|-------|-------|-----|------|-------|
| Posts | 968 | 323 | 323 | 1,614 |
| % | 60.0% | 20.0% | 20.0% | 100% |

**Splits compartidos**: Mismo archivo `.joblib` usado en BSL y ENR para comparación justa.

---

## 🔍 Análisis de Impacto

### ¿Por qué funciona?

1. **Información semántica adicional**: Las features ontológicas capturan relaciones conceptuales que TF-IDF no puede.

2. **Polaridad contextual**: Distinguir "IA es increíble" vs "IA es peligrosa" requiere analizar contexto léxico, no solo frecuencia de palabras.

3. **Dominio × Sentimiento**: La combinación de conceptos de dominio (ej: Tecnología, IA) con polaridad (Positivo/Negativo/Neutro) es más predictiva que cada componente por separado.

4. **Consistencia multi-modelo**: Los 3 modelos (LR, RF, XGBoost) muestran mejoras similares (+44-49%), validando la robustez de las features ontológicas.

### Limitaciones

1. **Recall bajo en Negativo**: Aunque todos los modelos ahora detectan la clase (vs F1=0.0 en BSL), solo capturan ~20-28% de casos negativos.

2. **Desbalance de clases**: 
   - Train: Negativo=145 (15%), Neutro=337 (35%), Positivo=486 (50%)
   - Ratio 1:3.4 entre Negativo y Positivo

3. **Cobertura ontológica incompleta**: 7.74% de posts sin features ontológicas (125/1,614).

4. **Trade-off tiempo/rendimiento**: 
   - XGBoost ENR: +16.7% tiempo entrenamiento vs +49% F1-macro (aceptable)
   - RF ENR: Similar tiempo vs +44.65% F1-macro

---

## ✅ Validación de Hipótesis

### Hipótesis Original
> "El enriquecimiento ontológico con features de polaridad contextual mejorará el F1-macro en +30-40% respecto al baseline TF-IDF."

### Resultado
- **Mejora observada (promedio 3 modelos)**: +46.67%
- **Rango esperado**: +30-40%
- **Rango observado**: +44.65% a +49.02%
- **Conclusión**: ✅ **HIPÓTESIS VALIDADA Y SUPERADA EN LOS 3 MODELOS**

### Evidencia Consolidada

| Modelo | BSL F1 | ENR F1 | Mejora % | Validación |
|--------|--------|--------|----------|------------|
| Logistic Regression | 0.3075 | 0.4501 | +46.35% | ✅ Supera +30% |
| Random Forest | 0.3180 | 0.4600 | +44.65% | ✅ Supera +30% |
| XGBoost | 0.2983 | 0.4445 | +49.02% | ✅ Supera +30% |

### Hallazgos Críticos

| Hallazgo | BSL | ENR | Impacto |
|----------|-----|-----|---------|
| Detecta clase Negativo | No (F1=0.0 en 3 modelos) | Sí (F1=0.20-0.27) | ✅ **Resuelve fallo crítico** |
| Mejora clase Positivo | F1=0.44-0.53 | F1=0.60-0.62 | ✅ +17-34% mejora |
| Mantiene clase Neutro | F1=0.49-0.52 | F1=0.48-0.53 | ✅ Estable |

---

## 💡 Conclusiones para Tesis

### Hallazgos Principales

1. **Las features ontológicas son críticas para detectar sentimiento negativo** en posts sobre IA.
   - Todos los modelos BSL: F1=0.0 (fallo total en los 3)
   - Todos los modelos ENR: F1=0.20-0.27 (detección exitosa)
   - **Mejora infinita** en esta clase crítica

2. **La polaridad contextual captura matices que TF-IDF no puede**.
   - Features de Dominio × Sentimiento dominan el ranking de importancia
   - Distinguir "Tecnología positivo" vs "Tecnología negativo" es más informativo que solo "tecnología"

3. **La mejora es robusta y consistente entre modelos**.
   - Promedio +46.67% (rango: +44.65% a +49.02%)
   - Supera expectativas (+30-40%) en los 3 casos
   - Valida que el beneficio es de las features, no del modelo específico

4. **XGBoost aprovecha mejor las features ontológicas** (+49.02% mejora relativa).
   - Sugiere que modelos de boosting pueden capturar interacciones complejas entre features TF-IDF y ontológicas

### Contribuciones al Campo

1. **Metodología validada** para integrar conocimiento ontológico en clasificación de sentimiento de dominio específico, con evidencia empírica en 3 algoritmos.

2. **37 features ontológicas v05** diseñadas específicamente para el dominio de IA, con cobertura del 92.26%.

3. **Evidencia empírica robusta** de que features de polaridad contextual superan significativamente a TF-IDF puro (+47% promedio).

4. **Datasets reproducibles** con splits compartidos, hashes verificables, y artefactos completos para los 3 modelos.

### Trabajo Futuro Inmediato (FASE 2)

1. **Deep Learning con features ontológicas**: 
   - BERT/RoBERTa fine-tuned
   - Concatenar embeddings con features ontológicas
   - Evaluar si DL reduce gap en clase Negativo

2. **Abordar desbalance de clases**: 
   - SMOTE ontológicamente guiado
   - Data augmentation con paráfrasis
   - Focal loss para clase minoritaria

3. **Expandir ontología**: 
   - Incorporar conceptos emergentes (GPT, LLM, etc.)
   - Agregar relaciones semánticas (sinonimia, antonimia)
   - Aumentar cobertura >95%

4. **Ensemble multi-modelo**: 
   - Combinar LR + RF + XGBoost (ENR)
   - Voting classifier con pesos optimizados
   - Potencialmente F1-macro >0.50

---

## 📁 Documentación Relacionada

### Análisis Completo
- **`FASE1_ML_Clasico_Completo.md`**: ⭐ **Documento principal** con análisis detallado de los 3 modelos, tablas comparativas, feature importance consolidado.
- **`FASE1_RandomForest_Baseline_Enriched.md`**: Análisis profundo específico de Random Forest (legacy, mantenido por compatibilidad).

### Análisis Técnico
- **`Analisis_Features_Ontologicas_v05.md`**: Descripción técnica de 37 features, pipeline de generación, ablation studies.

### Reproducibilidad
- **`Guia_Reproducibilidad_FASE1.md`**: Instrucciones paso a paso, troubleshooting, scripts automatizados.

### Notebooks
- **Logistic Regression**: 
  - BSL: `notebooks/BSL_ML_gld_tfidf_lr_01.ipynb`
  - ENR: `notebooks/ENR_ML_gld_tfidf_lr_01.ipynb`
- **Random Forest**: 
  - BSL: `notebooks/BSL_ML_gld_tfidf_rf_02.ipynb`
  - ENR: `notebooks/ENR_ML_gld_tfidf_rf_02.ipynb`
- **XGBoost**: 
  - BSL: `notebooks/BSL_ML_gld_tfidf_xgb_03.ipynb`
  - ENR: `notebooks/ENR_ML_gld_tfidf_xgb_03.ipynb`
- **Enriquecimiento**: `notebooks/ENR_GLD_enrichment_01.ipynb`

### Artifacts
- **Modelos BSL**: `artifacts/BSL/BSL_model_gld_tfidf_{lr_01,rf_02,xgb_03}.joblib`
- **Modelos ENR**: `artifacts/ENR/ENR_model_gld_tfidf_{lr_01,rf_02,xgb_03}.joblib`
- **Métricas**: JSON files en cada directorio
- **Datasets**: `data/silver/`, `data/gold/`

---

**Generado**: 2025-11-13  
**Versión**: 2.0 (actualizado con 3 modelos)  
**Estado**: ✅ Resultados validados y documentados - FASE 1 COMPLETADA
