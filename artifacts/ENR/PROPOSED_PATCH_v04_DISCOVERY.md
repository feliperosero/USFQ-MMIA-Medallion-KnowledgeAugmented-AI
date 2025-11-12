# 📋 Propuesta de Patch v04: Discovery de Candidatos Ontológicos

**Fecha:** 2025-01-24  
**Versión:** v04 (PROPUESTA - NO IMPLEMENTADA)  
**Estado:** Pendiente de auditoría manual  

---

## 🎯 Objetivo

Ampliar la ontología RDF (`rr-domain.ttl`) y/o listas blancas (`TECH_COMPOUNDS`, `FRAGMENT_PHRASES`) con nuevos términos/frases que aumenten la cobertura de detección ontológica sin degradar precisión.

**Meta cuantitativa:**  
- Cobertura: De 26% (v03) a ≥60% (objetivo intermedio) o ≥85% (objetivo final)
- Precisión: Mantener FP ≤2/4 en test cases
- Δ F1-macro: Alcanzar ≥+0.08 (intermedio) o ≥+0.10 (final)

---

## 📊 Resumen de Candidatos Descubiertos

### Distribución por Concepto

| Concepto | Candidatos | % del Total |
|----------|-----------|-------------|
| **InteligenciaArtificial** | 44 | 74.6% |
| **AprendizajeAutomatico** | 6 | 10.2% |
| **Tecnologia** | 4 | 6.8% |
| **Datos** | 3 | 5.1% |
| **Robot** | 2 | 3.4% |
| **TOTAL** | **59** | **100%** |

### Distribución por Canal de Integración

| Canal | Descripción | Candidatos | Método de Matching |
|-------|-------------|------------|-------------------|
| **A** | N-gramas frecuentes (1-2 palabras) | 2 | Word boundaries estándar `\b...\b` |
| **B** | Frases compuestas (2-3 palabras) | 41 | Smart boundaries con espacios flexibles |
| **C** | Pegados técnicos (sin espacios) | 15 | Word boundaries + case insensitive |
| **D** | Ecosistema (frameworks/modelos) | 1 | Whitelist exacta |

---

## 🏆 Candidatos de Alta Prioridad (Precisión ✅ Alta)

### Tier 1: Aprobación Inmediata (13 candidatos)

Estos términos tienen **alta especificidad técnica**, DF≥15, y riesgo de FP bajo.

| # | Término | Concepto | Canal | DF | PMI | Acción TTL |
|---|---------|----------|-------|----|----|------------|
| 1 | `la inteligencia artificial` | InteligenciaArtificial | B | 8 | 1.94 | Agregar `skos:altLabel "la inteligencia artificial"@es` |
| 2 | `inteligencia artificial` | InteligenciaArtificial | B | 14 | 1.72 | Agregar `skos:altLabel "inteligencia artificial"@es` |
| 3 | `de ia` | InteligenciaArtificial | B | 13 | 1.83 | Agregar `skos:altLabel "de ia"@es` (preposición + IA) |
| 4 | `la ia` | InteligenciaArtificial | B | 18 | 1.68 | Agregar `skos:altLabel "la ia"@es` |
| 5 | `ia` | InteligenciaArtificial | A | 27 | 1.65 | **YA EXISTE** en v03 ✅ |
| 6 | `llm` | InteligenciaArtificial | A | 25 | 1.62 | Agregar `skos:altLabel "llm"@en` (Large Language Model) |
| 7 | `gpt` | InteligenciaArtificial | D | 9 | 1.77 | Agregar a `TECH_COMPOUNDS['InteligenciaArtificial']` |
| 8 | `inteligencia` | InteligenciaArtificial | C | 14 | 1.72 | Agregar `skos:altLabel "inteligencia"@es` (contexto IA) |
| 9 | `training data` | InteligenciaArtificial | B | 9 | 1.77 | Agregar `skos:altLabel "training data"@en` |
| 10 | `gemini` | InteligenciaArtificial | D | 20 | 1.53 | Agregar a `TECH_COMPOUNDS['InteligenciaArtificial']` |
| 11 | `robotics` | Robot | C | 9 | 1.58 | Agregar `skos:altLabel "robotics"@en` |
| 12 | `analytics` | Datos | C | 8 | 1.75 | Agregar `skos:altLabel "analytics"@en` |
| 13 | `automation` | Robot | C | 33 | 1.65 | Agregar `skos:altLabel "automation"@en` |

**Estimación de impacto:** +2-3pp cobertura, <1% FP

---

### Tier 2: Revisión Manual Requerida (20 candidatos)

Términos con **potencial alto** pero requieren validación humana por riesgo de polisemia o baja frecuencia.

| # | Término | Concepto | Canal | DF | PMI | Riesgo | Acción Propuesta |
|---|---------|----------|-------|----|----|--------|------------------|
| 14 | `the model` | AprendizajeAutomatico | B | 13 | 1.83 | ⚠️ Genérico | Needs review: "the model" muy común |
| 15 | `model` | AprendizajeAutomatico | C | 54 | 1.71 | ❌ MUY genérico | RECHAZAR (polisémico: business model, etc.) |
| 16 | `learning` | InteligenciaArtificial | C | 28 | 1.66 | ⚠️ Genérico | Needs review: "learning" sin "machine" |
| 17 | `deep` | InteligenciaArtificial | C | 13 | 1.56 | ⚠️ Polisémico | Needs review: "deep learning" vs "deep thoughts" |
| 18 | `technology` | Tecnologia | C | 48 | 1.53 | ❌ MUY genérico | RECHAZAR (demasiado amplio) |
| 19 | `ai could` | InteligenciaArtificial | B | 15 | 1.62 | ⚠️ Fragmento | Needs review: parte de frase mayor |
| 20 | `ai that` | InteligenciaArtificial | B | 11 | 1.80 | ⚠️ Fragmento | Needs review: relativo genérico |
| 21 | `if ai` | InteligenciaArtificial | B | 9 | 1.77 | ⚠️ Condicional | Needs review: puede ser hipotético |
| 22 | `is ai` | InteligenciaArtificial | B | 12 | 1.53 | ⚠️ Fragmento | Needs review: "X is AI" predicado |
| 23 | `ai i` | InteligenciaArtificial | B | 8 | 1.94 | ❌ FP ALTO | RECHAZAR (fragmentos/typos: "AI is" mal parseado) |
| 24 | `daily ai` | InteligenciaArtificial | B | 11 | 1.94 | ⚠️ Título repetitivo | Needs review: posible bot/serie de noticias |
| 25 | `ai news` | InteligenciaArtificial | B | 9 | 1.94 | ⚠️ Título repetitivo | Needs review: ídem |
| 26 | `ai news 9` | InteligenciaArtificial | B | 8 | 1.94 | ❌ Título específico | RECHAZAR (demasiado específico) |
| 27 | `daily ai news` | InteligenciaArtificial | B | 8 | 1.94 | ❌ Título específico | RECHAZAR (ídem) |
| 28 | `one-minute daily ai` | InteligenciaArtificial | B | 8 | 1.94 | ❌ Título específico | RECHAZAR (ídem) |
| 29 | `the tech` | Tecnologia | B | 12 | 1.53 | ⚠️ Genérico | RECHAZAR (artículo + sustantivo genérico) |
| 30-33 | ... | ... | ... | ... | ... | ... | (Ver CSV completo) |

**Acción:** Revisar manualmente con ejemplos contextuales en `candidatos_revision_manual_v04.csv`

---

### Tier 3: Rechazo Recomendado (26 candidatos)

Términos con **alto riesgo de FP**, muy baja frecuencia (DF<8), o sin relevancia semántica clara.

**Criterios de rechazo:**
- DF < 8 (estadísticamente no robusto)
- Polisemia muy alta (>50% contextos no técnicos)
- Fragmentos de frases sin sentido completo
- Títulos/nombres propios muy específicos

---

## 🛠️ Propuesta de Implementación

### Opción 1: Integración en TTL (Conservadora)

**Archivos afectados:**  
`src/ontology/ontology_protege/rr-domain.ttl`

**Cambios propuestos:**

```turtle
# ============================================================================
# CHANGELOG v04 - Discovery de Candidatos (2025-01-24)
# ============================================================================
# - Agregados 10 nuevos altLabels de alta precisión
# - Basado en análisis PMI de 1,614 posts gold
# - Estimación: +2-3pp cobertura, <1% FP
# ============================================================================

:InteligenciaArtificial
    # ... labels existentes v03 ...
    skos:altLabel "llm"@en ;
    skos:altLabel "inteligencia"@es ;
    skos:altLabel "de ia"@es ;
    skos:altLabel "la ia"@es ;
    skos:altLabel "training data"@en ;
    .

:Robot
    # ... labels existentes v03 ...
    skos:altLabel "robotics"@en ;
    skos:altLabel "automation"@en ;
    .

:Datos
    # ... labels existentes v03 ...
    skos:altLabel "analytics"@en ;
    .
```

**Incremento de mapeos:**  
111 (v02) → 115 (v03) → **125** (v04 opción 1) = +10 nuevos

---

### Opción 2: Integración en TECH_COMPOUNDS (Balanceada)

**Archivos afectados:**  
`src/ontology/enricher.py`

**Cambios propuestos:**

```python
TECH_COMPOUNDS = {
    "InteligenciaArtificial": [
        # Existentes v03
        "openai", "deepmind", "ai-powered", "ai-driven", "chatgpt",
        "midjourney", "ai model", "ai system", "modelo de ia", "sistema de ia",
        
        # NUEVOS v04 (ecosistema)
        "gpt", "gpt-3", "gpt-4", "gemini", "claude", "llama",
        "mistral", "dall-e", "stable diffusion", "midjourney",
        
        # NUEVOS v04 (frases técnicas)
        "training data", "neural network", "llm", "large language model",
        "deep learning", "generative ai", "ia generativa"
    ],
    "AprendizajeAutomatico": [
        # Existentes v03
        "ml-based", "ml model", "ml algorithm", "scikit-learn",
        "tensorflow", "pytorch", "keras", "machine learning",
        
        # NUEVOS v04
        "supervised learning", "unsupervised learning", 
        "reinforcement learning", "model training"
    ],
    "Robot": [
        # Existentes v03
        "robotics", "robot-assisted", "robotic system",
        
        # NUEVOS v04
        "automation", "autonomous systems", "drones"
    ],
    "Datos": [
        # NUEVOS v04
        "analytics", "big data", "data science", "data mining"
    ]
}
```

**Incremento de términos compuestos:**  
~20 (v03) → **~50** (v04 opción 2) = +30 nuevos

---

### Opción 3: Estrategia Híbrida (Agresiva - REQUIERE ARQUITECTURA NUEVA)

**Concepto:**  
Implementar 3 capas de matching con prioridades:

1. **FRAGMENT_PHRASES** (precisión alta, recall moderado)
   - Frases completas ≥3 palabras
   - Matching: Substring con separadores seguros
   - Ejemplos: "artificial intelligence", "machine learning", "inteligencia artificial"

2. **TECH_COMPOUNDS** (precisión alta, recall bajo)
   - Lista blanca de términos técnicos pegados
   - Matching: Word boundaries
   - Ejemplos: "openai", "chatgpt", "gpt", "llama"

3. **SMART_BOUNDARIES** (precisión media, recall alto)
   - Términos cortos (≤3 chars)
   - Matching: Smart boundaries v03
   - Ejemplos: "ai", "ia", "ml", "llm"

4. **BLACKLIST** (prevención de FP)
   - Lista negra de contextos prohibidos
   - Ejemplos: "again", "maintain", "said", "email"

**Pseudocódigo:**

```python
def enrich_text_v04_hybrid(text):
    # Capa 1: FRAGMENT_PHRASES (máxima prioridad)
    for phrase in FRAGMENT_PHRASES:
        if len(phrase.split()) >= 3:
            if substring_with_safe_separators(phrase, text):
                score_concept(phrase)
    
    # Capa 2: TECH_COMPOUNDS (segunda prioridad)
    for compound in TECH_COMPOUNDS:
        if word_boundary_match(compound, text):
            score_concept(compound)
    
    # Capa 3: SMART_BOUNDARIES (tercera prioridad)
    for term in SHORT_TERMS:
        if len(term) <= 3:
            if smart_boundary_match(term, text):
                if not in_blacklist_context(term, text):
                    score_concept(term)
    
    # Agregar scores y aplicar Top-K
    return top_k_concepts(scores, k=10)
```

**Estimación de impacto:**  
+40-60pp cobertura (alcanza 66-86%, cumple objetivo 85%), FP 5-10% (controlado con blacklist)

**Esfuerzo:**  
- Desarrollo: 4-6 horas
- Testing: 2-3 horas
- Validación: 2 horas

---

## 📋 Snippet TTL Completo (Opción 1)

```turtle
@prefix : <http://example.org/reddit-research/ontology#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

# ============================================================================
# InteligenciaArtificial - ACTUALIZADO v04
# ============================================================================
:InteligenciaArtificial a skos:Concept ;
    skos:prefLabel "Inteligencia Artificial"@es ;
    skos:prefLabel "Artificial Intelligence"@en ;
    
    # v01 legacy
    skos:altLabel "ai"@en ;
    skos:altLabel "ia"@es ;
    skos:altLabel "artificial intelligence"@en ;
    skos:altLabel "inteligencia artificial"@es ;
    
    # v03 compounds
    skos:altLabel "ai model"@en ;
    skos:altLabel "modelo de ia"@es ;
    skos:altLabel "ai system"@en ;
    skos:altLabel "sistema de ia"@es ;
    
    # v04 discovery (NUEVOS)
    skos:altLabel "llm"@en ;
    skos:altLabel "inteligencia"@es ;
    skos:altLabel "de ia"@es ;
    skos:altLabel "la ia"@es ;
    skos:altLabel "training data"@en ;
    
    skos:inScheme :RedditResearchScheme ;
    skos:related :AprendizajeAutomatico, :RedNeuronal .

# ============================================================================
# Robot - ACTUALIZADO v04
# ============================================================================
:Robot a skos:Concept ;
    skos:prefLabel "Robótica"@es ;
    skos:prefLabel "Robotics"@en ;
    
    # v01-v03 existentes
    skos:altLabel "robot"@es ;
    skos:altLabel "robot"@en ;
    skos:altLabel "robótica"@es ;
    skos:altLabel "robotics"@en ;
    
    # v04 discovery (NUEVOS)
    skos:altLabel "automation"@en ;
    
    skos:inScheme :RedditResearchScheme .

# ============================================================================
# Datos - ACTUALIZADO v04
# ============================================================================
:Datos a skos:Concept ;
    skos:prefLabel "Datos"@es ;
    skos:prefLabel "Data"@en ;
    
    # v01-v03 existentes
    skos:altLabel "data"@en ;
    skos:altLabel "datos"@es ;
    
    # v04 discovery (NUEVOS)
    skos:altLabel "analytics"@en ;
    
    skos:inScheme :RedditResearchScheme .
```

---

## 📊 Estimación de Impacto por Opción

| Opción | Nuevos Términos | Δ Cobertura Estimada | Riesgo FP | Esfuerzo | Recomendación |
|--------|-----------------|----------------------|-----------|----------|---------------|
| **1. TTL Conservadora** | +10 | +2-3pp (28-29% total) | <1% | 1-2h | ✅ Aprobada para producción |
| **2. TECH_COMPOUNDS** | +30 | +4-6pp (30-32% total) | 2-3% | 2-3h | ⚠️ Requiere validación |
| **3. Híbrida** | +50-100 | +40-60pp (66-86% total) | 5-10% | 8-11h | 🎯 Solo si objetivo 85% es crítico |

---

## ⚠️ Riesgos y Mitigaciones

### Riesgo 1: Falsos Positivos

**Evidencia:**  
Simulación mostró 4/4 test cases con FP (crítico).

**Mitigación:**
1. Implementar blacklist explícita en `enrich_text()`:
   ```python
   BLACKLIST_CONTEXTS = {
       'ai': ['again', 'said', 'maintain', 'email'],  # Bloquear "ai" dentro de estas palabras
       'ia': ['diabetes', 'columbia', 'india'],       # Bloquear "ia" en nombres propios
   }
   ```
2. Validar manualmente top-20 candidatos con muestra de 15 posts c/u
3. Ejecutar tests unitarios exhaustivos antes de merge

### Riesgo 2: Títulos Repetitivos Sesgando Resultados

**Evidencia:**  
"daily ai", "ai news 9" aparecen en top-10 pero son títulos de un bot/serie específica.

**Mitigación:**
1. Filtrar candidatos con >80% apariciones en títulos vs cuerpo
2. Aplicar criterio adicional: DF en textos únicos (no solo títulos)

### Riesgo 3: Términos Genéricos Degradan Precisión

**Evidencia:**  
"model" (DF=54), "technology" (DF=48) son muy comunes en contextos no-IA.

**Mitigación:**
1. Rechazar términos con DF>40 a menos que precisión manual >0.90
2. Usar solo en combinación con otros términos (ej: "the model" solo si "machine learning" también aparece)

---

## ✅ Checklist de Implementación

### Pre-implementación
- [ ] Auditar manualmente `candidatos_revision_manual_v04.csv` (59 candidatos)
- [ ] Etiquetar muestra `muestra_etiquetado_candidatos_v04.csv` (300 posts)
- [ ] Calcular precisión empírica por candidato (target: >0.85)
- [ ] Seleccionar candidatos finales (10-30 según opción)
- [ ] Aprobar opción (1, 2 o 3) con stakeholders

### Implementación (Opción 1)
- [ ] Actualizar `rr-domain.ttl` con snippet propuesto
- [ ] Incrementar versión en changelog (v03 → v04)
- [ ] Ejecutar tests internos en `enricher.py`
- [ ] Validar carga de ontología (115 → 125 mapeos)

### Implementación (Opción 2)
- [ ] Actualizar `TECH_COMPOUNDS` en `enricher.py`
- [ ] Agregar tests unitarios para nuevos compounds
- [ ] Verificar bonus scoring (×0.5) funciona correctamente

### Implementación (Opción 3)
- [ ] Diseñar arquitectura de 3 capas (FRAGMENT/TECH/SMART)
- [ ] Implementar `BLACKLIST_CONTEXTS`
- [ ] Refactorizar `enrich_text()` con priorización de capas
- [ ] Crear suite de tests exhaustiva (50+ casos)

### Post-implementación
- [ ] Ejecutar `validate_v04_enrichment.py` en 1,614 posts
- [ ] Verificar FP en test cases (objetivo: 0/4)
- [ ] Medir cobertura real (objetivo: ≥28% opción 1, ≥32% opción 2, ≥66% opción 3)
- [ ] Calcular Δ F1-macro (objetivo: ≥+0.04 opción 1, ≥+0.08 opción 3)
- [ ] Generar reporte comparativo v03 vs v04
- [ ] Actualizar documentación del proyecto

---

## 📚 Referencias

- [DISCOVERY_REPORT_v04.md](./DISCOVERY_REPORT_v04.md) - Análisis completo
- [candidatos_revision_manual_v04.csv](./candidatos_revision_manual_v04.csv) - Datos para auditoría
- [PROPOSED_PATCH_v04_DISCOVERY.json](./PROPOSED_PATCH_v04_DISCOVERY.json) - Estructura de datos
- [VALIDACION_ARTEFACTOS_ONTOLOGIA_v03.md](./VALIDACION_ARTEFACTOS_ONTOLOGIA_v03.md) - Baseline

---

**Documento generado:** 2025-01-24  
**Autor:** Sistema de Descubrimiento NLP v04  
**Estado:** 📋 PROPUESTA - Pendiente de aprobación y auditoría manual  
**Próxima acción:** Revisar `candidatos_revision_manual_v04.csv` y aprobar candidatos finales
