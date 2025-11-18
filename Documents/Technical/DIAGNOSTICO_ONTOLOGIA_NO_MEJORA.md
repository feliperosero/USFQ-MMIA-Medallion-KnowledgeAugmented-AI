# 🔍 DIAGNÓSTICO: Por qué la Ontología NO Mejora el Desempeño

**Fecha**: 2025-11-11  
**Dataset**: Gold v05 (1,614 posts, 91.76% cobertura ontológica)  
**Problema**: El enriquecimiento ontológico **NO mejora** F1-macro vs baseline TF-IDF

---

## 📊 Evidencia del Problema

### Resultados del Análisis

| Configuración | F1-Macro | vs Baseline |
|--------------|----------|-------------|
| **Baseline TF-IDF (1000)** | **0.5326** | - |
| Híbrido TF-IDF (1000) + Ont×3 | 0.5259 | **-1.26%** ❌ |
| TF-IDF (500) + Ont×5 | 0.5085 | **-4.52%** ❌ |
| Híbrido + L1 Lasso | 0.4504 | **-15.43%** ❌ |
| **TF-IDF (5000) solo** | **0.5632** | **+5.75%** ✅ |
| TF-IDF (5000) + Ont (37) | 0.5645 | **+5.99%** ✅ |

**Hallazgo clave**: La ontología aporta solo +0.24pp adicionales cuando TF-IDF ya tiene 5000 features.

### Análisis de Features Ontológicas

**Problemas detectados**:

1. **Baja varianza**: 4/37 features con varianza < 0.01
   - `domain_density`, `modifier_density`, `emotion_density`, `domain_x_polarity`
   
2. **Baja correlación con sentimiento**: 19/37 features con |r| < 0.05
   - Incluye: `domain_2_AprendizajeAutomatico`, `domain_6_Algoritmo`, `domain_8_Automatizacion`, `domain_9_Etica`

3. **Modelo solo ontología**: F1=0.4124 (débil predictor por sí solo)

4. **Features más útiles** (top 5 por correlación):
   - `domain_1_InteligenciaArtificial`: |r| = 0.2173
   - `domain_density`: |r| = 0.2131
   - `emo_entusiasmo`: |r| = 0.1659
   - `weight_entusiasmo`: |r| = 0.1358
   - `domain_10_Innovacion`: |r| = 0.1188

---

## 🔬 Diagnóstico: ¿Por qué NO funciona?

### 1. **TF-IDF ya captura la información semántica**

El baseline con TF-IDF(1000-5000) ya captura las palabras clave relacionadas con los conceptos ontológicos:
- "inteligencia artificial", "machine learning", "robot", "automatización", etc.
- TF-IDF bi-grams (1,2) captura contexto local mejor que features agregadas

### 2. **Ontología demasiado simple/genérica**

Los 10 conceptos de dominio son **demasiado amplios** para discriminar sentimiento:
- **Problema**: Un post puede mencionar "IA" tanto en contexto positivo como negativo
- **Ontología actual**: Solo cuenta frecuencia, no captura polaridad del contexto

**Ejemplo**:
```
Post positivo: "IA revolucionará la medicina" → ont_domain_1_IA = 1.0
Post negativo: "IA destruirá empleos" → ont_domain_1_IA = 1.0
```
¡Misma feature, sentimientos opuestos!

### 3. **Features de emoción poco precisas**

Emociones detectadas (`miedo`, `ira`, `alegría`, `tristeza`) no tienen suficiente cobertura:
- Solo 28.9% de posts tienen emociones detectadas
- Dependen de diccionarios que pueden no capturar expresiones de Reddit

### 4. **Fallback diluye la señal**

8.24% de posts (133) tienen `ont_*=0.0`:
- Estos posts no aportan información ontológica
- El modelo aprende a ignorar features ontológicas por inconsistencia

### 5. **Redundancia con TF-IDF**

Features como `domain_1_InteligenciaArtificial` son redundantes con términos TF-IDF:
- TF-IDF ya tiene palabras: "ia", "inteligencia", "artificial", "machine_learning"
- Ontología no aporta información nueva, solo agrega dimensionalidad

---

## 💡 Recomendaciones para Mejorar la Hipótesis

### ✅ Cambios en la Ontología

#### 1. **Ontología más granular y específica**

En lugar de conceptos genéricos como "InteligenciaArtificial", usar:
- **Aplicaciones específicas**: `IA_Medicina`, `IA_Educacion`, `IA_Militar`
- **Aspectos técnicos**: `Sesgo_Algoritmico`, `Privacidad_Datos`, `Transparencia_IA`
- **Stakeholders**: `Trabajadores`, `Empresas`, `Gobierno`

**Ejemplo mejorado**:
```
Post: "IA médica salvará vidas pero hay riesgo de sesgo"
- Actual: ont_domain_1_IA=1.0, ont_emocion_miedo=1.0
- Mejorado: ont_IA_Medicina=1.0, ont_Sesgo_Algoritmico=1.0, ont_Beneficio_Social=1.0
```

#### 2. **Features contextuales de sentimiento**

Capturar polaridad de **cómo** se menciona el concepto:
- `ont_IA_Positivo`: Menciones de IA en contexto positivo
- `ont_IA_Negativo`: Menciones de IA en contexto negativo
- `ont_IA_Neutral`: Menciones descriptivas

**Implementación**: Usar ventana de ±5 palabras alrededor del término ontológico y analizar polaridad local

#### 3. **Features de interacción**

- `ont_IA × Miedo`: Interacción entre concepto y emoción
- `ont_IA × Negacion`: IA mencionada con negación
- `ont_Beneficio ÷ Riesgo`: Ratio de términos positivos/negativos

### ✅ Cambios en el Dataset

#### 4. **Más datos anotados**

Actualmente: 1,614 posts (muy pequeño para DL)
- **Recomendación**: Anotar al menos 5,000-10,000 posts
- Permite entrenar modelos más complejos que capturen interacciones

#### 5. **Anotación de aspectos**

Además de sentimiento global, anotar:
- **Sentimiento por aspecto**: ¿Qué opina sobre IA? ¿Sobre privacidad? ¿Sobre empleos?
- **Permite**: Ontología que captura aspectos específicos tiene más valor

### ✅ Cambios en el Modelado

#### 6. **Modelos de atención**

Usar transformers (BERT, RoBERTa) con:
- **Input**: Texto original
- **Features ontológicas como metadata**: Concatenar embeddings de texto con features `ont_*`
- **Attention sobre conceptos**: Modelo aprende a poner atención en menciones ontológicas

#### 7. **Ensemble de modelos**

- **Modelo 1**: TF-IDF solo (baseline)
- **Modelo 2**: Ontología solo (especialista)
- **Modelo 3**: Híbrido
- **Voting**: Combinar predicciones con pesos óptimos

#### 8. **Análisis por subgrupos**

Verificar si ontología ayuda en subconjuntos específicos:
- Posts **con alta densidad ontológica** (>5 conceptos)
- Posts **con emociones conflictivas**
- Posts de **ciertos subreddits**

---

## 🎯 Plan de Acción Propuesto

### Opción A: **Mejorar la Ontología Actual** (Recomendado)

1. **Expandir conceptos** de 10 → 50-100 conceptos más específicos
2. **Agregar polaridad contextual** (positivo/negativo por concepto)
3. **Features de interacción** (concepto × emoción, concepto × modificador)
4. **Re-entrenar y validar**

**Esfuerzo**: Medio (2-3 semanas)  
**Probabilidad de éxito**: Alta

### Opción B: **Cambiar a Aspectos Múltiples**

1. **Re-anotar dataset** con sentimiento por aspecto
2. **Crear ontología de aspectos** (privacidad, empleo, ética, etc.)
3. **Modelo multi-task** que predice sentimiento por aspecto
4. **Ontología guía qué aspectos buscar**

**Esfuerzo**: Alto (1-2 meses)  
**Probabilidad de éxito**: Muy alta

### Opción C: **Usar Transformers + Ontología**

1. **Fine-tune BERT/RoBERTa** en dataset actual
2. **Agregar features ontológicas** como vector adicional
3. **Modelo híbrido** (embeddings + ontología)
4. **Comparar** vs BERT solo

**Esfuerzo**: Medio (2-3 semanas)  
**Probabilidad de éxito**: Media-Alta

### Opción D: **Reconocer Limitación y Pivotar**

1. **Documentar hallazgo** de que TF-IDF suficiente para este dataset
2. **Cambiar foco** a interpretabilidad, no performance
3. **Valor de ontología**: Explicabilidad de decisiones, no F1
4. **Tesis**: "Ontología como herramienta de análisis exploratorio"

**Esfuerzo**: Bajo (documentación)  
**Probabilidad de éxito**: Alta (cambio de narrativa)

---

## 📝 Conclusión

**La hipótesis actual NO se sostiene con los datos**:
- Ontología actual NO mejora F1-macro
- TF-IDF solo es más efectivo
- 91.76% cobertura es alto, pero features son redundantes con TF-IDF

**Posibles causas**:
1. Conceptos ontológicos demasiado genéricos
2. No capturan polaridad contextual
3. Dataset muy pequeño (1,614 posts)
4. TF-IDF bi-grams ya captura información semántica relevante

**Recomendación**:
- **Corto plazo**: Documentar hallazgo, considerar Opción D
- **Largo plazo**: Implementar Opción B (aspectos) para tesis más robusta

---

## 📚 Referencias

- Análisis completo: `scripts/analyze_ontology_impact.py`
- Ejemplo optimizado: `ejemplos/quick_start_gold_v05_optimized.py`
- Dataset: `data/gold/gold_enriched_ontology_v05.parquet`
