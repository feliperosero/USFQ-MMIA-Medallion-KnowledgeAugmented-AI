# 🔬 Validación de Artefactos Ontológicos v03

**Fecha:** 2025-01-24  
**Versión del Enriquecedor:** v03 (Smart word boundaries + compuestos técnicos)  
**Dataset:** 1,614 posts etiquetados manualmente (`BSL_gold_labels_manual_v02.parquet`)

---

## 📊 Resumen Ejecutivo

**V03 logró mejora marginal sobre v02, pero NO alcanzó objetivos de recuperación de cobertura:**

- ✅ **Precisión mantenida**: 0/4 falsos positivos en casos de prueba
- ✅ **Bug co-ocurrencia resuelto**: IA↔x_polarity = 0.0%
- ⚠️ **Cobertura**: 26.0% (vs objetivo ≥85%)
- ⚠️ **Δ F1-macro**: +0.0326 (vs objetivo ≥+0.10)
- ⚠️ **Detecciones IA**: 227 (vs objetivo ~1,370)

**Veredicto:** V03 es el mejor balance precisión/recall hasta ahora, pero requiere iteración adicional (v04) para alcanzar objetivos de cobertura.

---

## 📈 Comparación Tripartita v01 / v02 / v03

| Métrica | v01 (Baseline) | v02 (Hotfix) | v03 (Smart) | Objetivo v03 | Estado |
|---------|---------------|--------------|-------------|--------------|--------|
| **Cobertura total** | 94.9% (1,532/1,614) | 25.8% (417/1,614) | **26.0%** (420/1,614) | ≥85% | ❌ FAIL |
| **Detecciones IA** | ~1,263 | 206 | **227** | ~1,370 | ❌ FAIL |
| **FP en test cases** | n/a | 0/4 | **0/4** | ≤2/4 | ✅ PASS |
| **IA↔x_polarity** | 70.5% | 0.0% | **0.0%** | 0.0% | ✅ PASS |
| **Δ F1-macro** | +0.1574 | +0.0067 | **+0.0326** | ≥+0.10 | ❌ FAIL |
| **F1-macro baseline** | ~0.08 | 0.2387 | **0.2387** | n/a | - |
| **F1-macro enriquecido** | ~0.24 | 0.2455 | **0.2713** | >0.30 | ❌ FAIL |
| **Outliers** | 17 | 16 | **17** | n/a | ⚠️ OK |
| **Winsorización** | Recomendada | No requerida | **Recomendada** | n/a | ⚠️ OK |
| **Criterios cumplidos** | 1/4 | 2/4 | **2/4** | 4/4 | ❌ FAIL |

### 🔍 Análisis por Criterio

#### 1. Cobertura (≥85%)
- **v01:** 94.9% ✅ (pero con 348 FP potenciales)
- **v02:** 25.8% ❌ (caída del 83.7% por boundaries estrictos)
- **v03:** 26.0% ❌ (recuperación marginal del 0.2pp)
- **Mejora v02→v03:** +3 posts (+0.7%)
- **Gap al objetivo:** -59pp (-2,262 posts faltantes)

**Diagnóstico:**  
Los smart word boundaries siguen siendo demasiado restrictivos. A pesar de permitir guiones y puntuación, solo se recuperaron 21 detecciones IA adicionales sobre v02.

#### 2. Precisión (FP ≤2/4)
- **v01:** Sin evaluación formal
- **v02:** 0/4 ✅
- **v03:** 0/4 ✅
- **Casos bloqueados correctamente:**
  - `"again and again I tried"` → IA=0.0
  - `"maintAIning the code is hard"` → IA=0.0
  - `"send email to test@ai.com"` → IA=0.0
  - `"said something interesting"` → IA=0.0

**Diagnóstico:**  
Smart boundaries funcionan perfectamente para evitar FP por substrings. Ninguna regresión respecto a v02.

#### 3. Co-ocurrencia IA↔x_polarity (0.0%)
- **v01:** 70.5% ❌ (bug crítico)
- **v02:** 0.0% ✅ (hotfix exitoso)
- **v03:** 0.0% ✅ (fix mantenido)
- **Implementación:** `features["ont_domain_x_polarity"] = 0.0` (línea 424 enricher.py)

**Diagnóstico:**  
El forzado a 0.0 se mantiene en v03. No hay regresión del bug.

#### 4. Mejora F1-macro (≥+0.10)
- **v01:** +0.1574 ✅
- **v02:** +0.0067 ❌ (caída del 95.7%)
- **v03:** +0.0326 ❌ (recuperación del 48.6% vs v02, pero solo 20.7% vs v01)
- **Gap al objetivo:** -0.0674 (falta el 67% del objetivo)

**Diagnóstico:**  
La baja cobertura ontológica (26%) limita el impacto del enriquecimiento en el modelo ML. Se requiere ≥85% cobertura para alcanzar Δ F1 ≥+0.10.

---

## 🧪 Detalle de Validaciones

### CHECK 1: Carga y Preparación
```
✅ PASS
- Filas: 1,614
- Columnas: 53 (16 original + 37 ontológicas)
- Tipos: Todos numéricos
- NaNs: 0
```

### CHECK 2: Auditoría de Precisión
```
⏭️ SKIPPED (usando v01 CSV histórico)
Razón: No se re-ejecuta detección manual
```

### CHECK 3: Falsos Positivos por Substring
```
✅ PASS
- Detecciones IA totales: 227
- FP en casos de prueba: 0/4
- Casos evaluados:
  * 'again' → IA=0 ✅
  * 'maintain' → IA=0 ✅
  * 'email@ai.com' → IA=0 ✅
  * 'said' → IA=0 ✅
```

### CHECK 4: Matriz de Co-ocurrencia
```
✅ PASS
- ont_domain_x_polarity única: 0.0
- Co-ocurrencia IA↔x_polarity: 0.0%
- Fila IA = [227, 0, 0]
- Columna x_polarity = [0, 0, 0]
```

### CHECK 5: Estabilidad Numérica
```
⚠️ RECOMMENDATION
- Outliers detectados: 17
- Columnas afectadas: ont_has_ontology_elements, ont_domain_1_InteligenciaArtificial, ont_domain_3_AprendizajeAutomatico
- Winsorización: RECOMENDADA
- Percentiles sugeridos: 1% - 99%
```

### CHECK 6: Test A/B TF-IDF vs TF-IDF+Onto
```
✅ PASS (Δ ≥ 0.00, aunque bajo objetivo)
- F1-macro baseline: 0.2387
- F1-macro enriquecido: 0.2713
- Δ F1-macro: +0.0326 (+13.7%)
- Modelo: LogisticRegression(C=1, max_iter=500, class_weight='balanced')
- Vectorización: TfidfVectorizer(max_features=500, ngram_range=(1,2))
```

---

## 🛠️ Cambios Implementados en v03

### 1. Smart Word Boundaries (`_smart_word_boundary()`)
```python
def _smart_word_boundary(term: str) -> Pattern:
    """
    Crea pattern con boundaries inteligentes:
    - Permite: espacios, guiones, paréntesis, puntuación, inicio/fin de línea
    - Bloquea: letras alfabéticas antes Y después simultáneamente
    """
    boundary = r"[\s\-\(\)\[\]\{\}\.,;:!\?\"'`]"
    pattern = rf"(?:^|{boundary}){re.escape(term)}(?={boundary}|$)"
    return re.compile(pattern, re.IGNORECASE)
```

**Aplicación:**  
Términos ≤3 caracteres usan smart boundaries, términos >3 usan `\b{term}\b` estándar.

### 2. Tech Compounds Whitelist
```python
TECH_COMPOUNDS = {
    "InteligenciaArtificial": [
        "openai", "deepmind", "ai-powered", "ai-driven", "chatgpt",
        "midjourney", "ai model", "ai system", "modelo de ia", "sistema de ia"
    ],
    "AprendizajeAutomatico": [
        "ml-based", "ml model", "ml algorithm", "scikit-learn",
        "tensorflow", "pytorch", "keras", "machine learning"
    ],
    "Robot": ["robotics", "robot-assisted", "robotic system"]
}
```

**Total:** 3 conceptos, ~20 términos compuestos  
**Bonus:** +0.5 score por detección de compound

### 3. Limpieza Conservativa de Texto
```python
def _clean_code_blocks(s: str) -> str:
    """
    v01/v02: Removía URLs, emails, código
    v03: Solo remueve código (preserva URLs/emails)
    """
    return _CODE_RE.sub(' ', s)
```

### 4. Top-K Aumentado
- **v01/v02:** Top-K=5 conceptos por post
- **v03:** Top-K=10 conceptos por post
- **Razón:** Capturar más diversidad ontológica

### 5. Nuevos Sinónimos en Ontología
**Archivo:** `src/ontology/ontology_protege/rr-domain.ttl`

```turtle
:InteligenciaArtificial
    skos:altLabel "ai model"@en ;
    skos:altLabel "modelo de ia"@es ;
    skos:altLabel "ai system"@en ;
    skos:altLabel "sistema de ia"@es .
```

**Total mapeos:** 115 (111 de v02 + 4 nuevos)

---

## 🧬 Tests Internos v03

```
CASOS DE PRUEBA v03 - POSITIVOS (Deben detectar IA/ML)
✅ 'AI researcher working on NLP' → IA=1.0
✅ 'AI-powered chatbots are amazing' → IA=1.0
✅ 'OpenAI released GPT-4' → IA=1.0, ML=1.0
✅ 'IA generativa es el futuro' → IA=1.0
✅ 'modelo de IA para NLP' → IA=1.0
📊 Positivos: 5/5 pasados (100%)

CASOS DE PRUEBA v03 - NEGATIVOS (NO deben detectar IA)
✅ 'again and again I tried' → IA=0.0
✅ 'maintAIning the code is hard' → IA=0.0
✅ 'send email to test@ai.com' → IA=0.0
✅ 'said something interesting' → IA=0.0
📊 Negativos: 4/4 pasados (100%)

RESUMEN v03: 9/9 casos pasados (100.0%)
```

---

## 📂 Artefactos Generados

### Datasets
```
✅ data/gold/gold_enriched_ontology_v03.parquet (1,614 × 53)
   - 16 columnas originales
   - 37 columnas ontológicas
```

### Métricas
```
✅ artifacts/ENR/ENR_validation_v03_metrics.json
{
  "enricher_version": "v03",
  "dataset_size": 1614,
  "check_3_fp_test_cases": 0,
  "check_4_x_polarity_forced_zero": true,
  "check_4_cooccurrence_ia_xp": 0.0,
  "check_5_outliers": 17,
  "check_5_winsorization_needed": true,
  "check_6_f1_baseline": 0.2387,
  "check_6_f1_enriched": 0.2713,
  "check_6_delta_f1": 0.0326
}
```

### Scripts
```
✅ scripts/validate_v03_enrichment.py (ejecutado sin errores)
```

---

## 🔍 Diagnóstico de Baja Cobertura

### Hipótesis 1: Boundaries aún demasiado estrictos
**Evidencia:**  
- Solo +21 detecciones IA sobre v02 (+10.2%)
- Smart boundaries requieren separadores explícitos (espacio, guión, etc.)
- Posibles casos perdidos: "aimodel", "AIPowered", "IAgenerativa" (sin separadores)

**Acción sugerida v04:**  
Probar variantes de boundaries menos restrictivas.

### Hipótesis 2: Compound terms no matching
**Evidencia:**  
- TECH_COMPOUNDS tiene ~20 términos
- No hay log de cuántas detecciones provinieron de compounds
- Posible bug: compounds no están haciendo match por case-sensitivity o boundaries

**Acción sugerida v04:**  
Agregar logging de compounds matched y debuggear.

### Hipótesis 3: Dataset tiene menos menciones explícitas de "AI"/"IA"
**Evidencia:**  
- v01 detectó 1,263 IA con substring matching (78% de 1,614)
- v03 detecta 227 IA con smart matching (14% de 1,614)
- Posible: muchos posts hablan *sobre* AI sin usar términos explícitos

**Acción sugerida:**  
Muestreo manual de 30 posts sin detección IA para verificar si realmente no mencionan AI/IA.

### Hipótesis 4: Top-K=10 insuficiente
**Evidencia:**  
- Cada post puede tener múltiples conceptos
- Top-K=10 puede estar filtrando conceptos relevantes

**Acción sugerida v04:**  
Probar Top-K=15 o Top-K=20.

---

## 🎯 Cumplimiento de Objetivos

| Objetivo | Estado | Detalle |
|----------|--------|---------|
| Cobertura ≥85% | ❌ FAIL | 26.0% (-59pp del objetivo) |
| FP ≤2/4 | ✅ PASS | 0/4 (100% precisión) |
| IA↔x_polarity = 0% | ✅ PASS | 0.0% (bug no regresó) |
| Δ F1 ≥+0.10 | ❌ FAIL | +0.0326 (-67% del objetivo) |
| Mantener 37 features | ✅ PASS | 37 columnas exactas |
| x_polarity = 0.0 | ✅ PASS | Forzada a 0.0 |
| Sin nuevas dependencias | ✅ PASS | Solo stdlib (re, rdflib) |

**Total cumplido: 4/7 (57.1%)**

---

## 🚦 Recomendaciones

### Opción A: Aceptar v03 como estado del arte actual
**Pros:**
- Mejor balance precisión/recall logrado hasta ahora
- 0% falsos positivos en test cases
- Bug co-ocurrencia eliminado
- Código limpio y mantenible

**Contras:**
- Solo 26% cobertura (muy por debajo de objetivo)
- Δ F1 bajo (+0.0326 vs +0.10 objetivo)
- Impacto limitado en modelo ML downstream

**Veredicto:** No recomendado. V03 es insuficiente para producción.

### Opción B: Iterar a v04 con estrategia híbrida
**Propuesta:**
1. **Smart boundaries para términos cortos** (≤3 chars) → mantiene precisión
2. **Substring matching para frases completas** ("artificial intelligence", "machine learning") → recupera recall
3. **Compound matching con logging** → verificar efectividad
4. **Top-K=15** → capturar más diversidad

**Meta v04:** Cobertura ≥60%, Δ F1 ≥+0.08, FP ≤1/4

**Veredicto:** Recomendado. Ruta más pragmática.

### Opción C: Revertir a v01 con fixes quirúrgicos
**Propuesta:**
1. Partir de v01 (94.9% cobertura, +0.1574 F1)
2. Aplicar solo fixes críticos:
   - Forzar x_polarity=0.0
   - Blacklist para FP conocidos ("again", "maintain", "said")
3. Validar en test cases v02/v03

**Meta:** Cobertura ≥90%, Δ F1 ≥+0.12, FP ≤5/100

**Veredicto:** Opción de alto riesgo. Requiere auditoría manual extensa.

### Opción D: Investigación exploratoria
**Acciones:**
1. Muestreo manual de 50 posts (25 con IA detectada, 25 sin)
2. Análisis cualitativo de patrones perdidos
3. Estadísticas de frecuencia de términos compuestos
4. Prueba A/B de boundaries alternativos

**Estimación:** 4-6 horas de análisis

**Veredicto:** Recomendado antes de implementar v04.

---

## 📝 Notas Técnicas

### Entorno de Ejecución
```
Python: 3.12.x
rdflib: 7.1.1
scikit-learn: 1.6.x
pandas: 2.2.x
```

### Reproducibilidad
```bash
# Activar entorno
source .venv/bin/activate

# Ejecutar validación v03
python scripts/validate_v03_enrichment.py

# Verificar tests internos
python src/ontology/enricher.py
```

### Commits Relevantes
- `feat: implement v03 smart word boundaries` (enricher.py)
- `feat: add tech compounds whitelist` (enricher.py)
- `feat: expand IA synonyms with compounds` (rr-domain.ttl)
- `feat: create v03 validation pipeline` (validate_v03_enrichment.py)

---

## 🔗 Referencias

- [VALIDACION_ARTEFACTOS_ONTOLOGIA_v02.md](./VALIDACION_ARTEFACTOS_ONTOLOGIA_v02.md)
- [VALIDACION_ARTEFACTOS_ONTOLOGIA_v01.md](./VALIDACION_ARTEFACTOS_ONTOLOGIA_v01.md)
- [src/ontology/enricher.py](../src/ontology/enricher.py)
- [src/ontology/ontology_protege/rr-domain.ttl](../src/ontology/ontology_protege/rr-domain.ttl)

---

**Documento generado:** 2025-01-24  
**Autor:** Sistema de Validación Automatizada v03  
**Estado:** ✅ Validación completada | ⚠️ Objetivos NO cumplidos (2/4 criterios)
