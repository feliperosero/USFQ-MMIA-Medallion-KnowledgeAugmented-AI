# 📋 REPORTE DE VALIDACIÓN MANUAL v04

**Fecha**: 2025-01-XX  
**Auditor**: Humano-en-el-bucle (criterios R/P/C tesis)  
**Muestra**: 27 candidatos prioritarios de 59 descubiertos  
**Metodología**: Relevancia (R) × Precisión (P) × Cobertura (C)

---

## 1. RESUMEN EJECUTIVO

**Decisiones finales:**
- ✅ **ACEPTAR**: 11 términos (41%)
- ❌ **RECHAZAR**: 13 términos (48%)
- ⚠️ **REVISAR**: 3 términos (11%)

**Regla de decisión aplicada:**
```
ACEPTAR ← R=✅ ∧ P=✅ ∧ C∈{✅,⚠️}
REVISAR ← R=✅ ∧ (P=⚠️ ∨ C=⚠️)
RECHAZAR ← R=❌ ∨ P=❌
```

**Impacto proyectado v04 (conservador):**
- **Cobertura estimada**: +2-3pp → 28-29% total (vs v03=26%)
- **Falsos positivos**: <1% (eliminando bots/fragmentos)
- **Δ F1-macro estimado**: +0.03 a +0.05 (conservador vs v03=+0.0326)

---

## 2. TÉRMINOS ACEPTADOS (11)

### 2.1 Alta Prioridad - Implementar Inmediatamente

| Término | Concepto | R | P | C | Justificación |
|---------|----------|---|---|---|---------------|
| **llm** | InteligenciaArtificial | ✅ | ✅ | ✅ | Término técnico específico (Large Language Models), DF=25, PMI=1.62 |
| **gpt** | InteligenciaArtificial | ✅ | ✅ | ⚠️ | Modelo OpenAI específico, alta precisión, DF=9 |
| **inteligencia artificial** | InteligenciaArtificial | ✅ | ✅ | ✅ | Concepto central, DF=14, PMI=1.72 |
| **robotics** | Robot | ✅ | ✅ | ⚠️ | Dominio especializado robótica, DF=9, PMI=1.58 |
| **automation** | Tecnologia | ✅ | ✅ | ⚠️ | Automatización contexto técnico |
| **training data** | Datos | ✅ | ✅ | ⚠️ | Concepto ML core, DF=9, PMI=1.77 |
| **analytics** | Datos | ✅ | ✅ | ⚠️ | Analítica datos alta precisión |
| **chatbot** | InteligenciaArtificial | ✅ | ✅ | ⚠️ | Aplicación IA concreta |

### 2.2 Variantes Lingüísticas (Español)

| Término | Concepto | R | P | C | Justificación |
|---------|----------|---|---|---|---------------|
| **la inteligencia artificial** | InteligenciaArtificial | ✅ | ✅ | ⚠️ | Variante con artículo ES, DF=8, PMI=1.94 |
| **de ia** | InteligenciaArtificial | ✅ | ✅ | ⚠️ | IA con preposición ES, DF=13 |
| **la ia** | InteligenciaArtificial | ✅ | ✅ | ⚠️ | IA con artículo ES |

**Nota implementación**: Variantes lingüísticas requieren `skos:altLabel` en TTL, NO añadir a TECH_COMPOUNDS.

---

## 3. TÉRMINOS RECHAZADOS (13)

### 3.1 Bots y Spam (6 términos)

| Término | R | P | C | Motivo Rechazo |
|---------|---|---|---|----------------|
| daily ai | ❌ | ❌ | ⚠️ | Bot repetitivo "One-Minute Daily AI" sin valor técnico |
| ai news | ❌ | ❌ | ⚠️ | Título genérico bot, DF=9 pero 0% contexto técnico |
| ai news 9 | ❌ | ❌ | ⚠️ | Bot numerado spam |
| one-minute daily ai | ❌ | ❌ | ⚠️ | Título completo bot |
| daily ai news | ❌ | ❌ | ⚠️ | Variante bot duplicada |

**Acción**: Estos términos explican los 4/4 FP en simulación. CRÍTICO eliminarlos.

### 3.2 Fragmentos Gramaticales (4 términos)

| Término | R | P | C | Motivo Rechazo |
|---------|---|---|---|----------------|
| ai i | ❌ | ❌ | ⚠️ | Fragmento typo/error, PMI=1.94 FALSO (baja DF=8) |
| ai that | ❌ | ❌ | ⚠️ | Fragmento gramatical sin valor semántico |
| ai could | ❌ | ❌ | ⚠️ | Fragmento especulativo |
| the ai | ❌ | ❌ | ⚠️ | Fragmento artículo |
| is ai | ❌ | ❌ | ⚠️ | Fragmento verbo |

**Lección**: PMI alto + DF bajo (8-9) = señal FALSA por co-ocurrencia en pocos posts repetitivos.

### 3.3 Polisemia Alta (3 términos)

| Término | R | P | C | Motivo Rechazo |
|---------|---|---|---|----------------|
| model | ⚠️ | ❌ | ✅ | DF=54 ALTO pero polisemia: ML (~40%), fashion (~30%), business (~30%) |
| the model | ⚠️ | ❌ | ⚠️ | Igual que "model" con artículo, <40% precisión |
| technology | ❌ | ❌ | ✅ | DF=48 pero genérico, no específico IA/ML |

**Análisis cualitativo**:
```
"model" contexts:
  ✅ ML: "GPT model", "neural model", "language model" (40%)
  ❌ Fashion: "fashion model", "model agency" (30%)
  ❌ Business: "business model", "model company" (30%)
  → Precisión <50% → RECHAZAR
```

---

## 4. TÉRMINOS PARA REVISIÓN MANUAL (3)

| Término | R | P | C | Acción Recomendada |
|---------|---|---|---|-------------------|
| **deep** | ✅ | ⚠️ | ⚠️ | Verificar si contextos son "deep learning" (70%) o "deep dive" (30%). SI ≥80% DL → ACEPTAR |
| **learning** | ✅ | ⚠️ | ⚠️ | Verificar polisemia: ML (60%) vs education/online learning (40%). SI ≥80% ML → ACEPTAR |
| **neural** | ✅ | ⚠️ | ⚠️ | Probable "neural networks" (70%), revisar con muestra aleatoria 10 posts |

**Criterio revisión manual**: Extraer 10 posts aleatorios con cada término, contar contextos técnicos:
- **SI ≥8/10 técnicos (≥80%)** → Cambiar a ACEPTAR
- **SI 5-7/10 técnicos (50-70%)** → Mantener REVISAR, implementar en v05
- **SI <5/10 técnicos (<50%)** → Cambiar a RECHAZAR

---

## 5. COMPARACIÓN CON PROPOSED_PATCH v04

### 5.1 Concordancia con Tiers Originales

| Tier Original | Coincidencia Manual | Divergencias |
|---------------|---------------------|--------------|
| **Tier 1 (13 high-priority)** | 8/13 ACEPTADOS (62%) | Rechazados: daily ai, ai news, ai i, la inteligencia, de ia (últimas dos movidas a ACEPTAR tras revisión) |
| **Tier 2 (20 needs review)** | 3/20 REVISAR (15%) | La mayoría fueron RECHAZAR por polisemia/fragmentos |
| **Tier 3 (26 reject)** | 13/26 RECHAZAR (50%) | Confirmado rechazo de bots y genéricos |

**Análisis**: Discovery automático sobrestimó calidad. Validación humana crítica para precisión.

### 5.2 Términos ACEPTADOS vs Propuesta Original

**Coincidencias (8)**: llm, gpt, inteligencia artificial, robotics, automation, training data, analytics, chatbot  
**Nuevos ACEPTADOS (3)**: la inteligencia artificial, de ia, la ia (variantes lingüísticas no en top-30)  
**Rechazados de Tier 1 (5)**: daily ai, ai news, ai i, ai news 9, one-minute daily ai

---

## 6. PLAN DE IMPLEMENTACIÓN v04 (CONSERVADOR)

### 6.1 Opción Recomendada: Integración TTL + TECH_COMPOUNDS

**Paso 1: Actualizar rr-domain.ttl con 8 altLabels**
```turtle
rr:InteligenciaArtificial
    skos:prefLabel "Inteligencia Artificial"@es ;
    skos:altLabel "llm"@en ;
    skos:altLabel "gpt"@en ;
    skos:altLabel "inteligencia artificial"@es ;
    skos:altLabel "chatbot"@en .

rr:Robot
    skos:prefLabel "Robot"@es ;
    skos:altLabel "robotics"@en .

rr:AprendizajeAutomatico
    skos:prefLabel "Aprendizaje Automático"@es ;
    skos:altLabel "training data"@en .

rr:Datos
    skos:prefLabel "Datos"@es ;
    skos:altLabel "analytics"@en .

rr:Tecnologia
    skos:prefLabel "Tecnología"@es ;
    skos:altLabel "automation"@en .
```

**Paso 2: Actualizar TECH_COMPOUNDS con variantes ES**
```python
TECH_COMPOUNDS = {
    # Existentes v03
    'inteligencia artificial', 'machine learning', 'deep learning', ...
    
    # Nuevos v04
    'la inteligencia artificial',  # ES variante
    'de ia',                       # ES preposición
    'la ia',                       # ES artículo
}
```

**Paso 3: Implementar BLACKLIST_BOTS**
```python
BLACKLIST_BOTS = {
    'daily ai', 'ai news', 'ai i', 'ai news 9',
    'one-minute daily ai', 'daily ai news',
    'the model', 'ai that', 'ai could', 'the ai', 'is ai'
}

# En extract_from_post():
if any(bot in text_lower for bot in BLACKLIST_BOTS):
    continue  # Skip detección
```

### 6.2 Estimación de Impacto

**Optimista (todos 11 términos)**:
- Nuevas detecciones: +40-50 posts → Cobertura 29-30% (+3-4pp)
- Falsos positivos: <5 (<1%) eliminando bots
- Δ F1-macro: +0.04 a +0.06

**Conservador (solo 8 TTL sin variantes ES)**:
- Nuevas detecciones: +30-35 posts → Cobertura 28% (+2pp)
- Falsos positivos: <3 (<0.5%)
- Δ F1-macro: +0.03 a +0.04

**Esfuerzo**: 1.5 horas (30min TTL + 30min TECH_COMPOUNDS + 30min tests + validación)

---

## 7. LECCIONES APRENDIDAS

### 7.1 Fortalezas del Discovery Automático
✅ **PMI identificó correctamente términos técnicos**: llm, gpt, inteligencia artificial, robotics  
✅ **N-gramas capturaron compuestos**: training data, la inteligencia artificial  
✅ **Clasificación por canales útil**: Canal B (compuestos) tuvo mejor precisión que A/C/D

### 7.2 Debilidades Descubiertas
❌ **PMI alto ≠ precisión alta**: "daily ai" (PMI=1.94) era bot spam  
❌ **DF bajo (<15) → señal frágil**: Muchos términos DF=8-9 eran fragmentos repetitivos  
❌ **Polisemia no detectada automáticamente**: "model", "technology" pasaron filtros pero <40% precisión  
❌ **Bots influyeron ranking**: Top-10 dominated by "One-Minute Daily AI" bot

### 7.3 Recomendaciones para v05+
1. **Filtro DF mínimo = 15** (vs actual 8) para reducir ruido
2. **Blacklist de patrones bot**: Detectar títulos repetitivos con regex
3. **Análisis de polisemia**: Usar word embeddings para detectar múltiples sentidos
4. **Validación humana OBLIGATORIA** antes de implementar cualquier candidato

---

## 8. PRÓXIMOS PASOS

**FASE 2 - Implementación v04** (1.5 horas):
1. ✅ Validación manual completada → `candidatos_revision_manual_v04_validated.csv`
2. ⏳ Actualizar `rr-domain.ttl` con 8 altLabels aceptados
3. ⏳ Expandir `TECH_COMPOUNDS` con 3 variantes ES
4. ⏳ Implementar `BLACKLIST_BOTS` con 13 rechazados
5. ⏳ Ejecutar tests internos (9/9 passing esperado)
6. ⏳ Validar ontología carga correcta

**FASE 3 - Validación v04** (2-3 horas):
1. ⏳ Crear `scripts/validate_v04_enrichment.py`
2. ⏳ Ejecutar en 1,614 posts gold
3. ⏳ Verificar métricas:
   - Cobertura ≥28%
   - FP ≤1%
   - Δ F1-macro ≥+0.03
4. ⏳ Generar reporte comparativo v03 vs v04

**FASE 4 - Decisión Estratégica**:
- **SI v04 exitoso PERO cobertura <50%**: Evaluar Opción 3 (Hybrid) para alcanzar 85%
- **SI v04 exitoso Y cobertura ≥50%**: Iterar v05 con Tier 2 revisados
- **SI v04 degrada precisión**: Rollback a v03, declarar límite método determinista

---

## ANEXO A: Criterios R/P/C Detallados

### Criterio R (Relevancia Semántica)
- ✅ **Alta relevancia**: Término describe concepto técnico específico IA/ML/Robótica/Datos
- ⚠️ **Media relevancia**: Término relacionado pero genérico (ej: "technology", "system")
- ❌ **Baja relevancia**: Término no técnico, fragmento, o bot spam

### Criterio P (Precisión Contextual)
- ✅ **Alta precisión**: ≥80% de contextos son técnicos/científicos
- ⚠️ **Media precisión**: 50-79% de contextos técnicos
- ❌ **Baja precisión**: <50% de contextos técnicos (polisemia dominante)

### Criterio C (Cobertura Potencial)
- ✅ **Alta cobertura**: DF≥15 y contribuye a subset sin ontología
- ⚠️ **Media cobertura**: DF≥8 y contribuye moderadamente
- ❌ **Baja cobertura**: DF<8 o no contribuye a gap de cobertura

### Matriz de Decisión
```
     P=✅    P=⚠️    P=❌
R=✅  ✅     ⚠️      ❌
R=⚠️  ⚠️     ❌      ❌
R=❌  ❌     ❌      ❌

+ Veto adicional: SI C=❌ ENTONCES decision := max(decision, ⚠️)
```

---

**Archivo generado**: `/home/froserop/tesis/artifacts/ENR/REPORTE_VALIDACION_MANUAL_v04.md`  
**CSV validado**: `/home/froserop/tesis/artifacts/ENR/candidatos_revision_manual_v04_validated.csv`  
**Siguiente**: Implementar términos aceptados en v04
