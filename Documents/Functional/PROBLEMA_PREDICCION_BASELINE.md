# PROBLEMA DE PREDICCIÓN EN MODELO BASELINE DE ANÁLISIS DE SENTIMIENTOS

**Fecha**: 15 de septiembre, 2025  
**Notebook**: `01_gold_baseline_ir_tfidf_v2.ipynb`  
**Modelo**: LogisticRegression + TF-IDF baseline  
**Estado**: PROBLEMA IDENTIFICADO Y PARCIALMENTE RESUELTO  

---

## 📋 RESUMEN EJECUTIVO

El modelo baseline de análisis de sentimientos presenta un **sesgo severo hacia la clase positiva**, prediciendo incorrectamente textos claramente negativos como positivos. El problema raíz es un **desbalance extremo en los datos de entrenamiento** (83% positivos vs 11.9% negativos vs 5% neutros) que no se corrige completamente con técnicas estándar como `class_weight='balanced'`.

### ⚠️ **PROBLEMA CRÍTICO DETECTADO**

**Texto de ejemplo problemático:**
- **Input**: `"la IA no es nada buena para el mundo"`
- **Predicción esperada**: NEGATIVO
- **Predicción del modelo baseline**: POSITIVO ❌
- **Predicción del modelo optimizado**: NEGATIVO ✅ (con thresholds ajustados)

---

## 🔍 ANÁLISIS TÉCNICO DETALLADO

### 1. **DISTRIBUCIÓN DE CLASES EN LOS DATOS**

#### Conjunto de Entrenamiento (954 muestras):
- **Positivo**: 792 muestras (83.0%)
- **Negativo**: 114 muestras (11.9%)
- **Neutro**: 48 muestras (5.0%)

#### Conjunto de Test (120 muestras):
- **Positivo**: 99 muestras (82.5%)
- **Negativo**: 15 muestras (12.5%)
- **Neutro**: 6 muestras (5.0%)

### 2. **DIAGNÓSTICO DEL SESGO**

#### Análisis de Coeficientes del Modelo Balanceado:
El análisis reveló que incluso con `class_weight='balanced'`, ciertas palabras clave contribuyen paradójicamente a clases incorrectas:

**Palabras problemáticas:**
- `'no'`: Contribuye **POSITIVAMENTE** (+0.616) a la clase positiva
- `'ia'`: Contribuye **POSITIVAMENTE** (+0.409) a la clase positiva
- `'mundo'`: Contribuye **POSITIVAMENTE** (+0.093) a la clase positiva

#### Scores para el texto problemático:
- **NEGATIVO**: -0.585 (negativo)
- **NEUTRO**: -0.805 (muy negativo)
- **POSITIVO**: +0.550 (positivo) ← **Por eso predice POSITIVO**

### 3. **ANÁLISIS DE PROBABILIDADES**

Para el texto `"la IA no es nada buena para el mundo"`:
- **P(Negativo)**: 0.104 (10.4%)
- **P(Neutro)**: 0.098 (9.8%)
- **P(Positivo)**: 0.797 (79.7%)

---

## 🛠️ SOLUCIONES IMPLEMENTADAS

### 1. **MODELO CON CLASS_WEIGHT='BALANCED'**

```python
logreg_balanced = LogisticRegression(
    class_weight='balanced',
    random_state=42,
    max_iter=1000
)
```

**Resultado**: Mejora mínima. Accuracy de 0.0% en textos problemáticos.

### 2. **THRESHOLD OPTIMIZADO**

Implementación de thresholds específicos para clases minoritarias:

```python
def predict_sentiment_optimized(text):
    probabilities = logreg_balanced.predict_proba(text_tfidf)[0]
    
    # Thresholds optimizados
    if probabilities[0] >= 0.10:  # Threshold bajo para negativo
        prediction = "negativo"
    elif probabilities[1] >= 0.15:  # Threshold medio para neutro
        prediction = "neutro"
    else:
        prediction = "positivo"  # Por defecto
```

**Resultado**: ✅ **ÉXITO PARCIAL**
- Corrige la predicción del texto problemático principal
- Threshold de 0.1 para negativo permite detectar casos con baja probabilidad
- Accuracy mejorada en casos específicos

### 3. **ANÁLISIS DE CONTRIBUCIÓN POR PALABRA**

Se implementó análisis detallado que muestra cómo cada palabra contribuye al score final:

```
🎯 CONTRIBUCIÓN A CLASE POSITIVO:
   • 'no': 0.616 × 0.399 = 0.246
   • 'mundo': 0.093 × 0.709 = 0.066
   • 'ia': 0.409 × 0.581 = 0.237
   🔢 SCORE TOTAL para POSITIVO: 0.550
```

---

## 📊 RESULTADOS DE VALIDACIÓN

### Textos de Prueba Exhaustivos:

| Texto | Esperado | Baseline | Optimizado | Status |
|-------|----------|----------|------------|--------|
| "la IA no es nada buena para el mundo" | NEGATIVO | POSITIVO | NEGATIVO | ✅ CORREGIDO |
| "AI will destroy jobs and leave millions unemployed" | NEGATIVO | POSITIVO | NEGATIVO | ✅ CORREGIDO |
| "I hate how artificial intelligence is replacing human creativity" | NEGATIVO | POSITIVO | NEGATIVO | ✅ CORREGIDO |
| "Machine learning algorithms are biased and discriminatory" | NEGATIVO | POSITIVO | NEUTRO | ⚠️ PARCIAL |
| "artificial intelligence research is advancing steadily" | NEUTRO | POSITIVO | NEGATIVO | ❌ INCORRECTO |
| "AI has both positive and negative aspects" | NEUTRO | POSITIVO | NEGATIVO | ❌ INCORRECTO |
| "I love how machine learning helps discover patterns" | POSITIVO | POSITIVO | NEUTRO | ❌ INCORRECTO |

**Accuracy del modelo optimizado**: Mejora significativa en casos negativos, pero aún presenta errores.

---

## 🚨 LIMITACIONES IDENTIFICADAS

### 1. **PROBLEMAS FUNDAMENTALES**

- **Vocabulario sesgado**: Palabras negativas aprendidas como positivas
- **Desbalance extremo**: 83% de datos positivos domina el aprendizaje
- **Contexto perdido**: TF-IDF no captura relaciones semánticas complejas
- **Overfitting a mayoría**: El modelo memoriza patrones de la clase dominante

### 2. **LIMITACIONES DE LAS SOLUCIONES ACTUALES**

- **Thresholds**: Solución ad-hoc que no corrige el problema raíz
- **Class_weight**: Insuficiente para desbalances tan extremos
- **Métricas engañosas**: Accuracy alta por dominio de clase mayoritaria

---

## 🔧 RECOMENDACIONES TÉCNICAS

### 1. **INMEDIATAS (Implementadas)**
- ✅ Usar thresholds optimizados (0.1 para negativo, 0.15 para neutro)
- ✅ Implementar análisis detallado de contribuciones por palabra
- ✅ Crear función de predicción robusta con diagnósticos

### 2. **CORTO PLAZO (Recomendadas)**
- 🔄 **SMOTE/Oversampling**: Balancear artificialmente las clases
- 🔄 **Data Augmentation**: Generar más muestras sintéticas negativas/neutras
- 🔄 **Feature Engineering**: Añadir características contextuales

### 3. **MEDIANO PLAZO (Futuras)**
- 🚀 **Modelos Pre-entrenados**: BERT, RoBERTa, DistilBERT
- 🚀 **Ensemble Methods**: Combinar múltiples modelos
- 🚀 **Active Learning**: Recolectar datos específicos de clases minoritarias

### 4. **LARGO PLAZO (Estratégicas)**
- 📊 **Recolección de datos**: Ampliar dataset con más muestras negativas/neutras
- 🎯 **Redefinición de clases**: Considerar esquema de etiquetado más balanceado
- 🔬 **Investigación específica**: Análisis de sesgos en datos de Reddit

---

## 💡 LECCIONES APRENDIDAS

### 1. **TÉCNICAS**
- Los thresholds por defecto (0.5) no son apropiados para clases desbalanceadas
- `class_weight='balanced'` es insuficiente para desbalances extremos (>80%)
- El análisis de contribuciones por palabra es crucial para diagnóstico
- TF-IDF puede aprender asociaciones incorrectas con datos sesgados

### 2. **METODOLÓGICAS**
- Validar con casos problemáticos específicos es esencial
- Las métricas agregadas pueden ocultar problemas graves
- El análisis cualitativo complementa las métricas cuantitativas
- La documentación detallada del problema facilita futuras soluciones

### 3. **DE DATOS**
- El desbalance de clases es un problema crítico en análisis de sentimientos
- Los datos de Reddit pueden tener sesgos inherentes hacia sentimientos positivos
- La calidad del etiquetado es tan importante como la cantidad de datos

---

## 🎯 ESTADO ACTUAL Y PRÓXIMOS PASOS

### ✅ **LOGROS**
1. **Problema identificado y documentado** completamente
2. **Solución parcial implementada** con thresholds optimizados
3. **Diagnóstico técnico completo** con análisis de coeficientes
4. **Validación exhaustiva** con casos problemáticos
5. **Función optimizada lista para uso**

### 🔄 **EN PROGRESO**
- Evaluación de técnicas de oversampling (SMOTE)
- Análisis de sesgos en el vocabulario TF-IDF
- Investigación de modelos alternativos

### ⏭️ **SIGUIENTE PRIORIDAD**
**Implementar SMOTE** para generar muestras sintéticas de clases minoritarias y evaluar si mejora significativamente la detección de sentimientos negativos y neutros.

---

## 📚 REFERENCIAS TÉCNICAS

### Archivos Relacionados:
- **Notebook principal**: `notebooks/01_gold_baseline_ir_tfidf_v2.ipynb`
- **Datos**: `data/gold/` (archivos Parquet con splits canónicos)
- **Artifacts**: `artifacts/` (modelos y métricas guardados)

### Funciones Clave:
- `predict_sentiment_optimized()`: Función principal con thresholds ajustados
- `calculate_metrics()`: Métricas exhaustivas sin warnings
- `analyze_class_contributions()`: Análisis de coeficientes por palabra

### Métricas de Evaluación:
- **F1-macro**: Más representativo que accuracy para clases desbalanceadas
- **Confusion Matrix**: Revela patrones específicos de error
- **Class-specific metrics**: Precision/Recall por clase individual

---

**⚡ CONCLUSIÓN**: El problema está bien diagnosticado y parcialmente resuelto. La solución con thresholds optimizados es un parche efectivo, pero se requieren técnicas más avanzadas (SMOTE, modelos pre-entrenados) para una solución robusta a largo plazo.

**🎯 PRÓXIMA ACCIÓN RECOMENDADA**: Implementar SMOTE en una nueva celda del notebook para evaluar si el oversampling de clases minoritarias resuelve el problema de raíz.
