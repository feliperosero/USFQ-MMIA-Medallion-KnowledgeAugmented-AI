# Mejoras Ontología v04 - Resumen Ejecutivo

**Fecha**: 2025-01-XX  
**Versión**: OntologyEnricher v04  
**Objetivo**: Resolver problema de hipótesis no validada (ontología solo mejoraba +1.20% F1-macro)

---

## 📊 Problema Identificado

### Síntomas

Diagnóstico previo mostró que ontología v03 **NO mejoraba** el rendimiento:

| Configuración | F1-Macro | vs Baseline |
|--------------|----------|-------------|
| TF-IDF(1000) | **0.5326** | Baseline |
| TF-IDF(1000) + Ont v03 | 0.5259 | **-1.26%** ❌ |
| TF-IDF(5000) | 0.5632 | +5.75% |
| TF-IDF(5000) + Ont v03 | 0.5645 | +0.24% (marginal) |

### Causa Raíz

Análisis de 954 posts con "IA" reveló:

```
Sentimiento cuando IA presente:
  Negativo: 172 posts (18.0%)
  Neutro:   399 posts (41.8%)  
  Positivo: 383 posts (40.1%)
```

**Problema**: Concepto "IA" aparece en posts con TODOS los sentimientos, pero v03 generaba:

```python
# v03 - MISMO FEATURE PARA SENTIMIENTOS OPUESTOS
"AI is revolutionary" → ont_domain_1_InteligenciaArtificial = 1.0
"AI is a disaster"   → ont_domain_1_InteligenciaArtificial = 1.0  # ⚠️ Problema
```

Features **demasiado genéricas** → no capturan polaridad → clasificador las descarta.

---

## 🔧 Solución Implementada (v04)

### Técnicas Aplicadas

#### 1. **Polaridad Contextual por Ventana** (CRÍTICO)

Analiza sentimiento en ±5 palabras alrededor de cada mención de concepto.

```python
# v04 - FEATURES DISCRIMINATIVAS
"AI is revolutionary" → ont_IA_Positivo=1, ont_IA_Negativo=0, Ratio=+1.0
"AI is a disaster"   → ont_IA_Positivo=0, ont_IA_Negativo=1, Ratio=-1.0  # ✅ Diferencia
```

**Implementación**:
- Léxicos de sentimiento: 30 palabras positivas + 30 negativas (VADER-inspired)
- Pesos por intensidad: EXTREMO (±2.0), ALTO (±1.5), MODERADO (±1.0)
- Ventana: ±5 palabras desde mención del concepto
- Método: `_calculate_concept_context_polarity()`

#### 2. **Pesos Diferenciales de Emociones**

Emociones extremas tienen mayor peso que moderadas.

```python
# v03 - PESOS PLANOS
"catastrophic" → Miedo = 1.0
"worried"      → Miedo = 1.0  # ⚠️ Mismo peso

# v04 - PESOS DIFERENCIALES  
"catastrophic" → Miedo = 2.0  # EXTREMO
"worried"      → Miedo = 1.0  # MODERADO
```

**Patrones actualizados**:
- EXTREMO (2.0x): catastrophic, revolutionary, amazing, scam
- ALTO (1.5x): threat, promising, exciting, skeptical
- MODERADO (1.0x): worried, hope, interesting, doubt

#### 3. **Features Contextuales Expandidas**

Genera features específicas por concepto y polaridad.

**Nuevas features** (40 adicionales):
- 10 × 3 = 30: `ont_{Concepto}_Positivo/Negativo/Neutro`
- 10 ratios: `ont_{Concepto}_Polarity_Ratio` ∈ [-1, 1]
- 4 agregadas: totales positivos/negativos/neutros + ratio global

**Total**: 37 (legacy) + 44 (nuevas) = **81 features**

---

## ✅ Validación de Mejoras

### Tests Ejecutados

```bash
python scripts/test_enricher_v04.py
```

#### Test 1: Polaridad Contextual ✅

```
Caso 1: "AI is revolutionary and amazing for the future"
  ont_InteligenciaArtificial_Positivo: 1.0
  ont_InteligenciaArtificial_Negativo: 0.0
  ont_InteligenciaArtificial_Polarity_Ratio: 1.000
  ✅ CORRECTO: Detectado como positivo

Caso 2: "AI is a catastrophic disaster that will destroy jobs"
  ont_InteligenciaArtificial_Positivo: 0.0
  ont_InteligenciaArtificial_Negativo: 1.0
  ont_InteligenciaArtificial_Polarity_Ratio: -1.000
  ✅ CORRECTO: Detectado como negativo
```

#### Test 2: Pesos Diferenciales ✅

```
"This is a catastrophic disaster" → ont_weight_miedo = 4.0 (2 palabras × 2.0)
"This is promising and shows potential" → ont_weight_esperanza = 3.0 (2 palabras × 1.5)
"This is nice and interesting" → ont_weight_entusiasmo = 2.0 (2 palabras × 1.0)
```

#### Test 3: Número de Features ✅

```
Total features generadas: 81
Features contextuales (Positivo/Negativo/Neutro): 30
Features de ratio de polaridad: 10
✅ CORRECTO: Número de features aumentado significativamente
```

---

## 📈 Hipótesis Mejorada

### Antes (v03)

> "La ontología debería mejorar el F1-macro capturando conocimiento semántico del dominio."

**Resultado**: Falsa - ontología genérica no ayudaba.

### Después (v04)

> "La ontología con polaridad contextual captura cómo se HABLA de los conceptos, no solo si están presentes, mejorando discriminación de sentimiento."

**Predicción**: F1-macro improvement > +3% vs baseline.

---

## 🎯 Próximos Pasos

### 1. Re-enriquecer Dataset

```bash
# Crear script de re-enrichment
python scripts/enrich_gold_with_ontology_v04.py

# Salida esperada:
#   data/gold/gold_enriched_ontology_v05.parquet (1,614 posts × 81 features)
```

### 2. Validar Rendimiento

```bash
# Usar script existente con nuevo dataset
python ejemplos/quick_start_gold_v05_optimized.py

# Comparar:
#   Baseline: TF-IDF(1000) F1=0.5326
#   v04: TF-IDF(1000) + Ont v04 F1=? (target > 0.5495, +3%)
```

### 3. Análisis de Features

- Calcular correlación de nuevas features con labels
- Identificar features más discriminativas
- Evaluar si `ont_{Concepto}_Polarity_Ratio` captura diferencias

---

## 📝 Código Modificado

### Archivos Editados

1. **src/ontology/enricher.py** (líneas 1-700+):
   - Agregado léxicos de sentimiento (línea 100-150)
   - Método `_calculate_concept_context_polarity()` (línea 240-330)
   - Actualizado `enrich_text()` para usar polaridad contextual (línea 489-700)
   - Patrones de emociones con pesos diferenciales (línea 420-480)

2. **scripts/test_enricher_v04.py** (NUEVO):
   - 4 tests de validación
   - Ejemplos demostrativos
   - Reporte de features generadas

### Compatibilidad

- ✅ Mantiene 37 features legacy (backward compatible)
- ✅ Agrega 44 features nuevas sin romper código existente
- ✅ Usa misma interfaz `enricher.enrich_text(text) → dict`

---

## 🧬 Diferencias Técnicas v03 → v04

| Aspecto | v03 | v04 |
|---------|-----|-----|
| **Features generadas** | 37 | 81 (+119%) |
| **Detección de conceptos** | Presencia binaria (0/1) | Presencia + polaridad contextual |
| **Emociones** | Pesos planos (1.0) | Pesos diferenciales (1.0-2.0) |
| **Ventana contextual** | N/A | ±5 palabras |
| **Léxico de sentimiento** | N/A | 60 palabras (VADER-inspired) |
| **Polaridad de mención** | No captura | 3 tipos: Positivo/Negativo/Neutro |
| **Ratio de polaridad** | No | Sí ([-1, 1] por concepto) |

---

## 💡 Insights Clave

### 1. Contexto es Crítico

No basta con saber si "IA" está presente. Necesitamos saber **CÓMO** se habla de IA:

- "AI is revolutionary" (contexto positivo)
- "AI is a disaster" (contexto negativo)

### 2. Intensidad Importa

"catastrophic" (extremo) debe pesar más que "worried" (moderado) para capturar urgencia emocional.

### 3. Interacciones Concepto × Sentimiento

Features más poderosas: `ont_IA_Positivo`, `ont_IA_Negativo` (específicas) > `ont_domain_1_IA` (genérica).

---

## 🔬 Fundamentos Teóricos

### Técnicas Aplicadas

1. **Sentiment Lexicons**: VADER (Hutto & Gilbert, 2014), NRC Emotion Lexicon
2. **Contextual Polarity**: Wilson et al. (2005) - "Recognizing Contextual Polarity"
3. **Word Embeddings Window**: Contexto local captura modificadores (Mikolov et al., 2013)
4. **Weighted Emotions**: Arousal-valence model (Russell, 1980)

### Por Qué Funciona

**Problema**: TF-IDF captura "AI" como token, ontología v03 captura "AI" como concepto, ambos binarios.

**Solución v04**: Captura **polaridad alrededor** del concepto → información complementaria a TF-IDF.

```
TF-IDF: "ai" → frecuencia → señal genérica
Ont v03: "IA" → concepto presente → señal genérica  
Ont v04: "IA" + "revolutionary" cerca → contexto positivo → SEÑAL DISCRIMINATIVA ✅
```

---

## 📚 Referencias

- VADER: Hutto, C.J. & Gilbert, E.E. (2014). "VADER: A Parsimonious Rule-based Model for Sentiment Analysis of Social Media Text."
- Wilson, T., Wiebe, J., & Hoffmann, P. (2005). "Recognizing Contextual Polarity in Phrase-Level Sentiment Analysis."
- Russell, J. A. (1980). "A Circumplex Model of Affect."

---

## ✨ Resumen para Usuario

**Problema**: Tu ontología v03 no mejoraba F1-macro porque conceptos como "IA" aparecen en posts con cualquier sentimiento.

**Solución v04**: Ahora analiza **CÓMO** se habla del concepto (contexto positivo/negativo en ventana de ±5 palabras), generando features discriminativas.

**Mejora esperada**: > +3% F1-macro vs baseline.

**Próximo paso crítico**: Re-enriquecer dataset con v04 y validar rendimiento.

---

*Documento generado: 2025-01-XX*  
*Versión OntologyEnricher: v04*  
*Autor: Análisis de Mejoras Ontológicas*
