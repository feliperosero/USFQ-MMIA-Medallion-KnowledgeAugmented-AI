# 📚 Documentación Técnica - Índice

Esta carpeta contiene toda la documentación técnica del proyecto de Análisis de Sentimiento en Reddit usando Ontologías.

---

## 📖 Documentación Principal

### 🎯 Dataset Gold v05

#### **[GUIA_USO_DATASET_GOLD_v05.md](./GUIA_USO_DATASET_GOLD_v05.md)** ⭐ **NUEVO**
> **Guía completa de uso del dataset enriquecido v05**

**Contenido**:
- ✅ Vista general del dataset (1,614 posts, 127 columnas)
- ✅ Estructura de columnas (6 grupos funcionales)
- ✅ 37 Features ontológicas explicadas en detalle
- ✅ Cómo identificar qué está enriquecido (91.76% cobertura)
- ✅ Estrategia de fallback (8.24% posts sin ontología)
- ✅ 5 Casos de uso con código completo
- ✅ Ejemplos prácticos de modelado
- ✅ Mejores prácticas y errores comunes
- ✅ Troubleshooting

**Para quién**:
- 👨‍💻 Desarrolladores que van a usar el dataset
- 📊 Data Scientists haciendo modelado ML/DL
- 🔬 Investigadores analizando features ontológicas

**Inicio rápido**:
```python
import pandas as pd

# Cargar dataset
df = pd.read_parquet("data/gold/gold_enriched_ontology_v05.parquet")

# Identificar posts enriquecidos (91.76%)
df_enriched = df[df['ont_has_ontology_elements'] > 0]

# Ver features ontológicas (37 columnas)
ont_cols = [col for col in df.columns if col.startswith('ont_')]
```

---

### 🧬 Ontología v04

#### **[DOCUMENTACION_ONTOLOGIA_v04.md](./DOCUMENTACION_ONTOLOGIA_v04.md)**
> **Documentación completa de la ontología OWL/SKOS v04**

**Contenido**:
- Arquitectura modular (4 archivos TTL)
- 750 triples RDF
- 119 mappings SKOS (español/inglés)
- 10 conceptos de dominio
- 4 emociones + 3 modificadores
- Validación SHACL
- Evolución v01 → v04

**Para quién**:
- 🧠 Ingenieros de ontologías
- 🔬 Investigadores en Web Semántica
- 📚 Estudiantes de representación del conocimiento

---

## 📊 Schemas y Estructuras de Datos

#### **[data-schemas.md](./data-schemas.md)**
> **Esquemas de datos para zonas Bronze, Silver y Gold**

**Contenido**:
- Zona Bronze: Datos crudos de Reddit
- Zona Silver: Datos limpios y deduplicados
- Zona Gold: Datos enriquecidos con ontología
- Campos y tipos de datos
- Ejemplos de registros

**Para quién**:
- 🏗️ Arquitectos de datos
- 👨‍💻 Desarrolladores del pipeline
- 📊 Analistas de datos

---

## 🔬 Análisis y Decisiones Técnicas

#### **[RESUMEN_IMPLEMENTACION_CNN1D.md](./RESUMEN_IMPLEMENTACION_CNN1D.md)** ⭐ **NUEVO**
> **Implementación completa de modelos CNN 1D para sentiment analysis**

**Contenido**:
- ✅ Arquitectura Kim (2014): CNN multi-kernel (kernels 3,4,5)
- ✅ Notebooks BSL y ENR implementados
- ✅ Comparación CNN vs BiLSTM (velocidad, captura secuencial, interpretabilidad)
- ✅ Resultados BSL: F1-macro=0.5512, Acc=62.85% (9 epochs, ~7s)
- ✅ Hiperparámetros alineados con literatura
- ✅ Fundamento teórico completo (Kim 2014, Zhang & Wallace 2017)
- ✅ Features ontológicas Top 9 integradas
- ✅ Visualizaciones y métricas detalladas

**Para quién**:
- 👨‍💻 Desarrolladores implementando modelos DL
- 🔬 Investigadores en NLP y sentiment analysis
- 📊 Data Scientists comparando arquitecturas CNN vs RNN

**Resultados destacados**:
```
CNN 1D Baseline (BSL):
- F1-Macro: 0.5512 | Accuracy: 62.85%
- Entrenamiento: 9 epochs, ~7 segundos (GPU H200)
- Parámetros: 1.87M
- Ventaja: 100x más rápido que BiLSTM
```

#### **[dataset-silver-eda.md](./dataset-silver-eda.md)**
> **Análisis exploratorio del dataset Silver**

**Contenido**:
- Distribución de posts por subreddit
- Estadísticas de texto (longitud, palabras)
- Análisis de engagement
- Calidad de datos

#### **[filtrado-estrategias.md](./filtrado-estrategias.md)**
> **Estrategias de filtrado y limpieza de datos**

**Contenido**:
- Criterios de filtrado Bronze → Silver
- Deduplicación
- Manejo de posts eliminados/borrados
- Validaciones de calidad

#### **[class-weight-balanced-decision.md](./class-weight-balanced-decision.md)**
> **Decisión técnica: class_weight='balanced'**

**Contenido**:
- Análisis de desbalanceo de clases (242/561/811)
- Comparación de estrategias (undersampling, oversampling, class_weight)
- Justificación de la elección
- Impacto en métricas

#### **[models-comparison.md](./models-comparison.md)**
> **Comparación de modelos ML/DL**

**Contenido**:
- Baseline vs Enriched
- TF-IDF + LogisticRegression
- XLM-RoBERTa, mBERT, SetFit
- Métricas de evaluación (F1-macro, precision, recall)
- Análisis de performance

---

### 🧠 Implementaciones Deep Learning

#### **[RESUMEN_IMPLEMENTACION_CNN1D.md](./RESUMEN_IMPLEMENTACION_CNN1D.md)** ⭐ **COMPLETADO**
> **Documentación completa: CNN 1D Baseline y Enriched**

**Contenido**:
- ✅ Notebooks creados: BSL_DL_gld_cnn1d_02 y ENR_DL_gld_cnn1d_02
- ✅ Arquitectura CNN 1D (Kim 2014): Multi-kernel [3,4,5]
- ✅ Diferencias CNN vs BiLSTM (tabla comparativa)
- ✅ Hiperparámetros y configuración
- ✅ Features ontológicas Top 9 integradas
- ✅ Resultados completos BSL y ENR
- ✅ Análisis comparativo: +0.27% F1 con ontología
- ✅ Sustento bibliográfico (Kim 2014, Zhang 2017)
- ✅ Recomendaciones para producción

**Resultados**:
- CNN BSL: F1=0.5512, Acc=62.85%, ~7 seg
- CNN ENR: F1=0.5527, Acc=60.06%, ~12 seg
- Mejora con ontología: +0.27% F1 (marginal)
- Clase Neutro: +13.2% F1 ✅ | Clase Positivo: -7.4% F1 ⚠️

**Para quién**:
- 🔬 Investigadores comparando arquitecturas DL
- 📊 Data Scientists evaluando CNN para sentiment analysis
- 👨‍💻 Desarrolladores implementando modelos en producción

#### **[RESUMEN_IMPLEMENTACION_MISTRAL.md](./RESUMEN_IMPLEMENTACION_MISTRAL.md)** ⭐ **NUEVO - FASE 2**
> **Implementación Mistral-7B con LoRA fine-tuning para sentiment analysis**

**Contenido**:
- ✅ Notebook creado: BSL_DL_gld_mistral_03.ipynb
- ✅ Arquitectura Mistral-7B (7 billion parámetros)
- ✅ LoRA fine-tuning (rank=16, alpha=32)
- ✅ Quantization 4-bit NF4 (~7-8 GB VRAM)
- ✅ Prompt engineering para clasificación de sentimiento
- ✅ Hiperparámetros optimizados para GPU H200
- ✅ Sustento bibliográfico (Jiang 2023, Hu 2021 LoRA, Dettmers 2023 QLoRA)
- ✅ Comparación vs CNN/BiLSTM (contexto largo, multilingüe, transfer learning)
- ⏳ Pendiente: Ejecutar notebook (~15-20 min)

**Arquitectura destacada**:
- Mistral-7B-Instruct-v0.2 (32 decoder layers)
- Sliding Window Attention (hasta 32k tokens)
- Grouped-Query Attention (reduce memoria)
- LoRA adapters (~70M params entrenables = 1% del total)

**Ventajas sobre CNN/BiLSTM**:
- Contexto largo: 32k tokens vs 246 (CNN)
- Multilingüe nativo (ES/EN)
- Zero-shot y few-shot capability
- Transfer learning superior
- F1 esperado: 0.62-0.65 (vs 0.55 CNN)

**Para quién**:
- 🔬 Investigadores en LLMs y sentiment analysis
- 📊 Data Scientists evaluando modelos transformer
- 👨‍💻 Desarrolladores con GPU disponible (≥8GB VRAM)

#### **[RESULTADOS_CNN1D_BSL.md](./RESULTADOS_CNN1D_BSL.md)**
> **Resumen ejecutivo: CNN 1D Baseline (solo texto)**

**Contenido**:
- Métricas detalladas por clase
- Matriz de confusión y análisis de errores
- Observaciones de overfitting (Train F1=0.98 vs Val=0.55)
- Comparación con literatura (Kim 2014: 81.5% MR dataset)
- Velocidad: ~7 segundos (9 epochs, NVIDIA H200)

#### **[RESULTADOS_CNN1D_ENR.md](./RESULTADOS_CNN1D_ENR.md)** ⭐ **NUEVO**
> **Resumen ejecutivo: CNN 1D + Features Ontológicas**

**Contenido**:
- Métricas test: F1=0.5527, Acc=60.06%
- Comparación vs BSL: +0.27% F1-Macro
- Análisis de impacto por clase (Neutro +13%, Positivo -7%)
- Interpretación: CNN no aprovecha features globales
- Recomendaciones: BiLSTM mejor para fusión ontología
- Conclusión: BSL preferible para producción (más simple, rápido)

---

## 🗂️ Ontología - Subcarpeta Especializada

### **[Ontology/](./Ontology/)**
> **Documentación detallada de la ontología**

Contenido:
- Conceptos de dominio (IA, ML, Tecnología, etc.)
- Emociones VAD (Valencia, Arousal, Dominancia)
- Modificadores de polaridad
- Validación SHACL
- Ejemplos de uso

---

## 🔍 Mapa de Navegación Rápida

### Por Rol

**👨‍💻 Desarrollador/Data Scientist**:
1. Lee: [GUIA_USO_DATASET_GOLD_v05.md](./GUIA_USO_DATASET_GOLD_v05.md)
2. Complementa con: [data-schemas.md](./data-schemas.md)
3. Modelos: [models-comparison.md](./models-comparison.md)

**🧠 Investigador en Ontologías**:
1. Lee: [DOCUMENTACION_ONTOLOGIA_v04.md](./DOCUMENTACION_ONTOLOGIA_v04.md)
2. Explora: [Ontology/](./Ontology/)
3. Dataset: [GUIA_USO_DATASET_GOLD_v05.md](./GUIA_USO_DATASET_GOLD_v05.md)

**🏗️ Arquitecto de Datos**:
1. Lee: [data-schemas.md](./data-schemas.md)
2. Flujo: [filtrado-estrategias.md](./filtrado-estrategias.md)
3. EDA: [dataset-silver-eda.md](./dataset-silver-eda.md)

**📊 Analista/Estudiante**:
1. Empieza con: [GUIA_USO_DATASET_GOLD_v05.md](./GUIA_USO_DATASET_GOLD_v05.md)
2. Contexto: [DOCUMENTACION_ONTOLOGIA_v04.md](./DOCUMENTACION_ONTOLOGIA_v04.md)
3. Modelado: [models-comparison.md](./models-comparison.md)
4. Deep Learning: [RESUMEN_IMPLEMENTACION_CNN1D.md](./RESUMEN_IMPLEMENTACION_CNN1D.md)
5. Resultados CNN: [RESULTADOS_CNN1D_BSL.md](./RESULTADOS_CNN1D_BSL.md) y [RESULTADOS_CNN1D_ENR.md](./RESULTADOS_CNN1D_ENR.md)

### Por Tema

**🎯 Dataset**:
- [GUIA_USO_DATASET_GOLD_v05.md](./GUIA_USO_DATASET_GOLD_v05.md) ← **PRINCIPAL**
- [data-schemas.md](./data-schemas.md)
- [dataset-silver-eda.md](./dataset-silver-eda.md)

**🧠 Deep Learning**:
- [RESUMEN_IMPLEMENTACION_CNN1D.md](./RESUMEN_IMPLEMENTACION_CNN1D.md) ← **CNN 1D (COMPLETADO)**
- [RESUMEN_IMPLEMENTACION_MISTRAL.md](./RESUMEN_IMPLEMENTACION_MISTRAL.md) ← **Mistral-7B (NUEVO - FASE 2)**
- [RESULTADOS_CNN1D_BSL.md](./RESULTADOS_CNN1D_BSL.md) ← **CNN Baseline**
- [RESULTADOS_CNN1D_ENR.md](./RESULTADOS_CNN1D_ENR.md) ← **CNN Enriched**
- [models-comparison.md](./models-comparison.md) ← **Comparación ML/DL**

**🧬 Ontología**:
- [DOCUMENTACION_ONTOLOGIA_v04.md](./DOCUMENTACION_ONTOLOGIA_v04.md) ← **PRINCIPAL**
- [Ontology/](./Ontology/)

**🤖 Modelos ML/DL**:
- [RESUMEN_IMPLEMENTACION_MISTRAL.md](./RESUMEN_IMPLEMENTACION_MISTRAL.md) ← **Mistral-7B (FASE 2 - NUEVO)**
- [RESUMEN_IMPLEMENTACION_CNN1D.md](./RESUMEN_IMPLEMENTACION_CNN1D.md) ← **CNN 1D (FASE 2)**
- [models-comparison.md](./models-comparison.md)
- [class-weight-balanced-decision.md](./class-weight-balanced-decision.md)

**🔧 Pipeline de Datos**:
- [filtrado-estrategias.md](./filtrado-estrategias.md)
- [data-schemas.md](./data-schemas.md)

---

## 📝 Resumen Ejecutivo

### Dataset Gold v05

| Métrica | Valor |
|---------|-------|
| **Archivo** | `data/gold/gold_enriched_ontology_v05.parquet` |
| **Filas** | 1,614 (100% preservadas) |
| **Columnas** | 127 |
| **Features ontológicas** | 37 (prefijo `ont_*`) |
| **Cobertura ontológica** | 91.76% (1,481 posts) |
| **Fallback** | 8.24% (133 posts con `ont_*=0.0`) |
| **Splits** | Train=968, Val=323, Test=323 (60/20/20) |
| **Labels** | Negativo=242, Neutro=561, Positivo=811 |
| **SHA-256** | `2d016aa3d3db404a...` |
| **Tamaño** | 3.21 MB |

### Ontología v04

| Métrica | Valor |
|---------|-------|
| **Formato** | OWL/SKOS modular |
| **Archivos TTL** | 4 (core, sentiment, domain, shapes) |
| **Triples RDF** | 750 |
| **Mappings SKOS** | 119 (español/inglés) |
| **Conceptos de dominio** | 10 (IA, ML, Tecnología, Datos, Algoritmo, Robot, Automatización, Ética, Innovación, Futuro) |
| **Emociones** | 4 (miedo, ira, alegría, tristeza) |
| **Modificadores** | 3 (intensificador, negación, atenuador) |
| **Validación** | SHACL automática |

---

## 🔗 Enlaces Útiles

- **Notebook de generación**: `notebooks/ENR_GLD_enrichment_validation_01.ipynb`
- **Scripts de validación**: `scripts/validate_enrichment_quality_v04.py`
- **Ontología TTL**: `data/gold/ontology/rr-*.ttl`
- **Metadata**: `data/gold/gold_enriched_ontology_v05_metadata.json`
- **Artefactos**: `artifacts/ENR/`

---

## 📅 Última Actualización

**Fecha**: 2025-11-11  
**Versión Dataset**: v05  
**Versión Ontología**: v04  
**Estado**: ✅ Production Ready

---

## 📧 Contribuciones

Para agregar nueva documentación:
1. Crea archivo `.md` en esta carpeta
2. Actualiza este `README.md` con enlace
3. Sigue estructura: Título, Contenido, Para quién, Ejemplos

**Convenciones**:
- Archivos en mayúsculas: `NOMBRE_DOCUMENTO.md` (documentos principales)
- Archivos en minúsculas: `nombre-documento.md` (documentos secundarios)
- Subcarpetas: `PascalCase/` (ej: `Ontology/`)
