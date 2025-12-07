# 📊 Análisis de Inconsistencias: Tesis vs Proyecto

**Documento generado**: 2025-12-07
**Propósito**: Identificar y documentar discrepancias entre el documento de tesis (tesis_FR-16.pdf) y los artifacts del proyecto

---

## 🔴 INCONSISTENCIAS CRÍTICAS

### 1. Métricas de ML Clásico (Tabla II de la Tesis)

Las métricas reportadas en la **Tabla II** de la tesis (página 5) **NO corresponden** a los experimentos actuales del proyecto.

#### Valores en la Tesis (INCORRECTOS):

| Modelo | F1 BSL | F1 ENR | Mejora | Acc BSL | Acc ENR |
|--------|--------|--------|--------|---------|---------|
| LR | 0.31 | 0.45 | +46.35% | 0.44 | 0.50 |
| RF | 0.32 | 0.46 | +44.65% | 0.44 | 0.52 |
| XGB | 0.30 | 0.44 | +49.02% | – | – |

#### Valores Reales del Proyecto (CORRECTOS):

| Modelo | F1 BSL | F1 ENR | Mejora | Fuente |
|--------|--------|--------|--------|--------|
| LR | **0.5743** | **0.5857** | **+1.99%** | `BSL_metric_gld_tfidf_lr_01.json`, `ENR_metric_gld_tfidf_lr_01.json` |
| RF | **0.5261** | **0.5494** | **+4.42%** | `BSL_metric_gld_tfidf_rf_02.json`, `ENR_metric_gld_tfidf_rf_02.json` |
| XGB | **0.5527** | (sin ENR) | – | `BSL_metric_gld_tfidf_xgb_03.json` |

#### Origen del Error:

Las métricas de la tesis provienen de **experimentos legacy obsoletos** encontrados en:
- `Deprecated/Artifacts_Legacy/Archivos_Legacy/metrics_baseline.json`
- `Deprecated/Artifacts_Legacy/Archivos_Legacy/metrics_enriched.json`

**Características del experimento legacy (DEFECTUOSO):**
- Dataset: 1,102 posts (no 1,614)
- Splits: 70/15/15 (no 60/20/20)
- **PROBLEMA CRÍTICO**: El modelo baseline **no predecía clases 0 y 1** (colapso de predicción a clase 2)
- F1 BSL test: 0.3023 (modelo defectuoso)
- F1 ENR test: 0.4815
- Mejora aparente: +59.25% (falsa, causada por baseline defectuoso)

---

### 2. División de Datos (Splits)

| Aspecto | Tesis | Proyecto Real |
|---------|-------|---------------|
| **Train/Val/Test** | 70% / 15% / 15% | 60% / 20% / 20% |
| **Train size** | ~1,130 (implícito) | 968 |
| **Val size** | ~242 (implícito) | 323 |
| **Test size** | ~242 (implícito) | 323 |

**Cita de la tesis (incorrecta):**
> "El dataset Gold se divide en 70 % entrenamiento, 15 % validación y 15 % prueba"

**Valor real del proyecto:**
- Fuente: `data/gold/gold_enriched_ontology_metadata.json`
- Train: 968 (60%), Val: 323 (20%), Test: 323 (20%)

---

### 3. Cobertura Ontológica (Discrepancia Menor)

| Aspecto | Tesis | Proyecto |
|---------|-------|----------|
| Cobertura | 91.76% | 92.26% |

**Impacto**: Bajo. Diferencia de 0.5% es aceptable.

---

## ✅ MÉTRICAS COHERENTES

Las siguientes métricas **SÍ coinciden** entre tesis y proyecto:

### CNN1D (Tabla III de la Tesis)

| Modelo | Tesis | Proyecto | Estado |
|--------|-------|----------|--------|
| CNN BSL F1 | 0.5512 | 0.5512 | ✅ Correcto |
| CNN ENR F1 | 0.5527 | 0.5527 | ✅ Correcto |
| CNN BSL Acc | 0.6285 | 0.6285 | ✅ Correcto |
| CNN ENR Acc | 0.6006 | 0.6006 | ✅ Correcto |

### Mistral-7B (Tabla III de la Tesis)

| Modelo | Tesis | Proyecto | Estado |
|--------|-------|----------|--------|
| Mistral BSL F1 | 0.4740 | 0.4740 | ✅ Correcto |
| Mistral ENR F1 | 0.4833 | 0.4833 | ✅ Correcto |
| Mistral BSL Acc | 0.5820 | 0.5820 | ✅ Correcto |
| Mistral ENR Acc | 0.5573 | 0.5573 | ✅ Correcto |

### Dataset (Sección III-E de la Tesis)

| Aspecto | Tesis | Proyecto | Estado |
|---------|-------|----------|--------|
| Posts Silver | ~35,855 | 35,855 | ✅ Correcto |
| Posts Gold | 1,614 | 1,614 | ✅ Correcto |
| Features ontológicas | 37 | 37 | ✅ Correcto |
| Conceptos dominio | 10 | 10 | ✅ Correcto |
| Subreddits | 13 | 13 | ✅ Correcto |

---

## 📋 ACCIONES REQUERIDAS PARA LA TESIS

### Prioridad ALTA (Afectan validez científica):

1. **Corregir Tabla II**: Reemplazar métricas de ML clásico con valores correctos
   - LR: 0.5743 → 0.5857 (+1.99%)
   - RF: 0.5261 → 0.5494 (+4.42%)
   - XGB: 0.5527 → (evaluar ENR o remover)

2. **Corregir Sección IV-A**: Cambiar splits de 70/15/15 a 60/20/20

3. **Reescribir Sección V-A**: El análisis de "mejoras cercanas al 46%" es incorrecto
   - Las mejoras reales son de ~2-4%
   - El análisis cualitativo debe ajustarse

4. **Actualizar Figura 6**: El gráfico de comparación F1-macro ML debe reflejar valores correctos

### Prioridad MEDIA:

5. **Actualizar cobertura ontológica**: De 91.76% a 92.26%

6. **Revisar conclusiones sobre árboles**: La afirmación sobre RF/XGB con mejoras de 44-49% es incorrecta

---

## 🔍 INVESTIGACIÓN DEL ORIGEN

### ¿Por qué existen estas discrepancias?

1. **Experimento legacy defectuoso**: El proyecto original tenía un bug que causaba colapso de predicción en el baseline
2. **Dataset expandido**: El dataset creció de 1,102 a 1,614 posts
3. **Splits modificados**: Se cambió de 70/15/15 a 60/20/20 para mejor validación
4. **Tesis no actualizada**: Los cambios al proyecto no se reflejaron en el documento

### Archivos Legacy que contienen las métricas incorrectas:

```
Deprecated/Artifacts_Legacy/Archivos_Legacy/
├── metrics_baseline.json          # F1=0.3023 (baseline defectuoso)
├── metrics_enriched.json          # F1=0.4815
└── enriched_vs_baseline_comparison.json  # Mejora +59.25%
```

---

## 📊 RESUMEN EJECUTIVO

| Categoría | Estado | Impacto |
|-----------|--------|---------|
| **ML Clásico (LR, RF, XGB)** | 🔴 INCORRECTO | ALTO - Afecta conclusiones principales |
| **CNN1D** | ✅ CORRECTO | N/A |
| **Mistral-7B** | ✅ CORRECTO | N/A |
| **Splits de datos** | 🔴 INCORRECTO | MEDIO - Afecta reproducibilidad |
| **Dataset size** | ✅ CORRECTO | N/A |
| **Features ontológicas** | ✅ CORRECTO | N/A |
| **Cobertura ontológica** | 🟡 LEVE DIFERENCIA | BAJO |

---

**Documento generado automáticamente por análisis de coherencia**
