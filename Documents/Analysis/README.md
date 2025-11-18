# Documentación de Análisis - Índice

**Última actualización**: 2025-11-13  
**Estado**: Completo - FASE 1 (3 modelos)

---

## 📚 Contenido de la Documentación

Esta carpeta contiene la documentación completa de los experimentos de clasificación de sentimiento en posts de Reddit sobre Inteligencia Artificial, con enfoque en el impacto de features ontológicas.

### Documentos Disponibles

#### 🆕 1. FASE1_ML_Clasico_Completo.md
**Tipo**: Resumen ejecutivo FASE 1 completa  
**Tamaño**: ~40 KB  
**Audiencia**: Todos (overview completo)

**Contenido**:
- Resumen de los 3 modelos de ML clásico (LR, RF, XGBoost)
- Tabla comparativa unificada
- Análisis detallado por modelo
- Feature importance consolidado
- Conclusiones y recomendaciones para FASE 2

**Cuándo consultar**:
- **Para obtener una vista completa de FASE 1** ⭐
- Para comparar los 3 modelos de ML clásico
- Para escribir sección de Resultados (comparación multi-modelo)
- Para decidir qué modelo usar en producción

**Secciones clave**:
- §Resumen Ejecutivo: Tabla con los 3 modelos
- §1-3: Resultados detallados (LR, RF, XGBoost)
- §Análisis Comparativo: Rendimiento y mejora relativa
- §Conclusiones: Mejor modelo y recomendaciones

---

#### 2. FASE1_RandomForest_Baseline_Enriched.md
**Tipo**: Análisis profundo Random Forest  
**Tamaño**: ~50 KB  
**Audiencia**: Investigadores, revisores de tesis (detalle RF)

**Contenido**:
- Resumen ejecutivo de resultados FASE 1
- Comparación detallada Baseline vs Enriched
- Análisis de desempeño por clase
- Feature importance ranking
- Validación de hipótesis
- Conclusiones y recomendaciones

**Cuándo consultar**:
- Para entender los resultados principales
- Para escribir sección de Resultados de la tesis
- Para comparar con otras fases de experimentación
- Para responder preguntas de revisores

**Secciones clave**:
- §2: Configuración Experimental
- §4: Resultados Detallados BSL
- §5: Resultados Detallados ENR
- §6: Comparación Directa
- §8: Validación de Hipótesis

---

#### 2. Analisis_Features_Ontologicas_v05.md
**Tipo**: Documentación técnica  
**Tamaño**: ~45 KB  
**Audiencia**: Desarrolladores, científicos de datos

**Contenido**:
- Arquitectura de 37 features ontológicas
- Descripción técnica de cada feature
- Análisis estadístico de distribuciones
- Feature importance detallado
- Pipeline de generación de features
- Ablation studies

**Cuándo consultar**:
- Para entender cómo funcionan las features ontológicas
- Para implementar features similares en otros proyectos
- Para depurar problemas con features
- Para escribir sección de Metodología

**Secciones clave**:
- §2: Arquitectura de Features (taxonomía completa)
- §3.1-3.10: Descripción de conceptos individuales
- §4.4: ont_total_negativo_mentions (feature más importante)
- §6: Proceso de Generación (código Python)

---

#### 3. Guia_Reproducibilidad_FASE1.md
**Tipo**: Guía práctica  
**Tamaño**: ~35 KB  
**Audiencia**: Cualquier persona que quiera reproducir los experimentos

**Contenido**:
- Requisitos de software y hardware
- Instrucciones paso a paso
- Scripts de automatización
- Troubleshooting común
- Checklist de validación
- Verificación de resultados

**Cuándo consultar**:
- Para reproducir experimentos desde cero
- Para validar resultados en otro entorno
- Para resolver problemas de ejecución
- Para preparar demostración del trabajo

**Secciones clave**:
- §2: Requisitos Previos
- §3: Ejecución de Experimentos (paso a paso)
- §4: Validación de Resultados
- §5: Troubleshooting (problemas comunes)

---

## 🎯 Guía de Uso Según Objetivo

### Para Escribir la Tesis

#### Sección: Introducción
- No requiere documentos técnicos de esta carpeta
- Usar referencias del proyecto general

#### Sección: Marco Teórico
- **Analisis_Features_Ontologicas_v05.md** §1-2 (conceptos ontológicos)
- Complementar con literatura externa

#### Sección: Metodología
- **Guia_Reproducibilidad_FASE1.md** §2 (configuración experimental)
- **Analisis_Features_Ontologicas_v05.md** §3 (descripción de features)
- **FASE1_RandomForest_Baseline_Enriched.md** §2 (datasets y splits)

#### Sección: Resultados
- **FASE1_RandomForest_Baseline_Enriched.md** §4-7 (resultados completos)
- **Analisis_Features_Ontologicas_v05.md** §5 (importancia de features)

#### Sección: Discusión
- **FASE1_RandomForest_Baseline_Enriched.md** §8-9 (validación e insights)
- **Analisis_Features_Ontologicas_v05.md** §7 (ablation studies)

#### Sección: Conclusiones
- **FASE1_RandomForest_Baseline_Enriched.md** §9 (conclusiones y trabajo futuro)

---

### Para Reproducir Experimentos

**Orden recomendado**:

1. **Leer**: `Guia_Reproducibilidad_FASE1.md` §1-2 (requisitos)
2. **Ejecutar**: `Guia_Reproducibilidad_FASE1.md` §3 (paso a paso)
3. **Validar**: `Guia_Reproducibilidad_FASE1.md` §4 (verificación)
4. **Comparar**: `FASE1_RandomForest_Baseline_Enriched.md` §6 (resultados esperados)

**Si algo falla**:
- Consultar `Guia_Reproducibilidad_FASE1.md` §5 (troubleshooting)
- Verificar checklist en §6

---

### Para Entender las Features Ontológicas

**Ruta de aprendizaje**:

1. **Conceptos básicos**:
   - `Analisis_Features_Ontologicas_v05.md` §1-2 (arquitectura)

2. **Features específicas**:
   - `Analisis_Features_Ontologicas_v05.md` §3.1-3.10 (cada concepto)
   - `Analisis_Features_Ontologicas_v05.md` §4 (features globales)

3. **Implementación**:
   - `Analisis_Features_Ontologicas_v05.md` §6 (pipeline técnico)

4. **Impacto**:
   - `Analisis_Features_Ontologicas_v05.md` §7 (análisis de impacto)
   - `FASE1_RandomForest_Baseline_Enriched.md` §7 (feature importance)

---

### Para Presentar Resultados

#### Presentación a audiencia técnica:

**Diapositivas recomendadas**:
1. Configuración: `FASE1_RandomForest_Baseline_Enriched.md` §2
2. Resultados clave: `FASE1_RandomForest_Baseline_Enriched.md` Resumen Ejecutivo (tabla)
3. Impacto por clase: `FASE1_RandomForest_Baseline_Enriched.md` §6
4. Features importantes: `Analisis_Features_Ontologicas_v05.md` §5
5. Conclusiones: `FASE1_RandomForest_Baseline_Enriched.md` §9

#### Presentación a audiencia no técnica:

**Enfoque**:
1. Problema: Clasificar sentimiento sobre IA en redes sociales
2. Solución: Agregar features ontológicas (conocimiento del dominio)
3. Resultado: +44.7% mejora (mostrar tabla del Resumen Ejecutivo)
4. Impacto: Permite detectar opiniones negativas que antes se perdían

**Usar**: Principalmente `FASE1_RandomForest_Baseline_Enriched.md` (evitar tecnicismos de Features)

---

## 📊 Tablas y Figuras Clave

### Tablas Principales

| # | Título | Ubicación | Uso Recomendado |
|---|--------|-----------|-----------------|
| T1 | Resumen BSL vs ENR | FASE1 §Resumen Ejecutivo | Presentaciones, abstract |
| T2 | Distribución de Labels | FASE1 §2 | Metodología |
| T3 | Resultados BSL por Clase | FASE1 §4 | Análisis baseline |
| T4 | Resultados ENR por Clase | FASE1 §5 | Análisis enriched |
| T5 | Comparación Directa | FASE1 §6 | Resultados principales |
| T6 | Top 10 Features Ontológicas | Features §5 | Feature importance |
| T7 | Ablation Studies | Features §7 | Validación experimental |

### Conceptos para Visualización

**Recomendación**: Crear figuras a partir de estos datos

| # | Figura Sugerida | Datos en | Tipo |
|---|-----------------|----------|------|
| F1 | Bar chart BSL vs ENR | FASE1 Resumen Ejecutivo | Comparación |
| F2 | Confusion matrix BSL | FASE1 §4 | Heatmap |
| F3 | Confusion matrix ENR | FASE1 §5 | Heatmap |
| F4 | Feature importance (top 20) | Features §5 | Barras horizontales |
| F5 | Distribución de labels | FASE1 §2 | Pie chart |
| F6 | Ablation study impact | Features §7 | Barras |
| F7 | Correlación entre features | Features §5 | Heatmap |

---

## 🔗 Enlaces a Código y Datos

### Notebooks de Análisis
- **BSL**: `/notebooks/BSL_ML_gld_tfidf_rf_02.ipynb`
- **ENR**: `/notebooks/ENR_ML_gld_tfidf_rf_02.ipynb`
- **Enriquecimiento**: `/notebooks/ENR_GLD_enrichment_01.ipynb`

### Artifacts Generados
- **BSL model**: `/artifacts/BSL/BSL_model_gld_tfidf_rf_02.joblib`
- **ENR model**: `/artifacts/ENR/ENR_model_gld_tfidf_rf_02.joblib`
- **Métricas BSL**: `/artifacts/BSL/BSL_metric_gld_tfidf_rf_02.json`
- **Métricas ENR**: `/artifacts/ENR/ENR_metric_gld_tfidf_rf_02.json`

### Datasets
- **Silver**: `/data/silver/silver.parquet`
- **Labels**: `/data/labels/BSL_gold_labels_manual_v02.parquet`
- **Gold Enriched**: `/data/gold/gold_enriched_ontology.parquet`

### Código Fuente
- **OntologyEnricher**: `/src/ontology/enricher.py`
- **Feature extraction**: `/src/ontology/extractor.py`
- **Utils**: `/src/utils/artifact_paths.py`

---

## 📝 Convenciones de Nomenclatura

### Prefijos de Archivos
- **FASE1_** : Documentos de la primera fase de experimentación (Random Forest)
- **Analisis_** : Documentos de análisis técnico profundo
- **Guia_** : Documentos prácticos de procedimientos

### Nomenclatura de Features
- **ont_** : Prefijo de todas las features ontológicas
- **_Positivo / _Negativo / _Neutro** : Sufijo de polaridad contextual
- **_mentions** : Sufijo de contadores agregados
- **_score / _density** : Sufijo de métricas normalizadas

### Nomenclatura de Modelos
- **BSL** : Baseline (solo TF-IDF)
- **ENR** : Enriched (TF-IDF + Ontología)
- **rf_02** : Random Forest versión 02 (optimizado)
- **lr_01** : Logistic Regression versión 01 (original)

---

## ⚠️ Notas Importantes

### Control de Versiones

Los documentos en esta carpeta están sincronizados con:
- **Branch**: develop
- **Commit**: [últimos cambios 2025-11-13]
- **Tag**: fase1_final

### Actualización de Documentos

Si se modifican experimentos o datos:

1. **Regenerar documentación** ejecutando:
   ```bash
   python scripts/generate_analysis_docs.py
   ```

2. **Actualizar fecha** en encabezado de cada documento

3. **Verificar consistencia** entre documentos (métricas deben coincidir)

### Coherencia de Datos

**CRÍTICO**: Todos los documentos deben reportar las mismas métricas:
- BSL F1-macro: 0.3180
- ENR F1-macro: 0.4600
- Mejora: +44.7%

Si encuentras inconsistencias, reportar inmediatamente.

---

## 📖 Lecturas Recomendadas

### Para Profundizar en Metodología
1. `GUIA_USO_DATASET_GOLD_v05.md` (en `/Documents/Operations/`)
2. `ANALISIS_REPRODUCIBILIDAD_ONTOLOGIA.md` (en raíz del proyecto)
3. Notebooks de validación en `/notebooks/`

### Para Entender Arquitectura
1. `/Documents/Architecture/` (documentación de diseño)
2. `/Documents/Technical/` (especificaciones técnicas)
3. `/src/ontology/README.md` (si existe)

### Para Contexto de Dominio
1. `/Documents/Ontology/` (diseño de ontología)
2. `/Documents/References/` (papers relacionados)
3. Documentación de Protégé en `/src/ontology/ontology_protege/`

---

## 🤝 Contribuciones

### Cómo Reportar Errores en Documentación

1. Verificar que el error no esté en `Guia_Reproducibilidad_FASE1.md` §5 (troubleshooting)
2. Anotar:
   - Documento afectado
   - Sección específica
   - Error encontrado vs esperado
   - Evidencia (screenshot, log, etc.)
3. Crear issue en repositorio con tag `documentation`

### Cómo Sugerir Mejoras

Agregar a `/Documents/Analysis/TODO.md`:
- Feature solicitada
- Razón / caso de uso
- Prioridad (baja/media/alta)

---

## 📅 Historial de Versiones

| Versión | Fecha | Cambios | Autor |
|---------|-------|---------|-------|
| 1.0 | 2025-11-13 | Creación inicial de documentación FASE 1 | Sistema automatizado |
| - | - | Pendiente FASE 2 (Deep Learning) | - |
| - | - | Pendiente análisis comparativo multi-fase | - |

---

## 📞 Contacto

**Mantenedor del proyecto**: Felipe Rosero  
**Email**: [contacto del proyecto]  
**Repositorio**: https://github.com/feliperosero/analisis_sentimental_reddit

---

**Este índice fue generado automáticamente el 2025-11-13**  
**Última verificación de enlaces**: 2025-11-13  
**Estado**: ✅ Todos los documentos disponibles
