# Documentación de Ontología - Análisis de Sentimiento en IA

**Categoría:** Ontology  
**Última actualización:** 2025-11-12  
**Versión actual:** v04.1 (Óptima +10.82% F1-macro)

---

## 📋 Contenido

Esta carpeta contiene documentación completa del desarrollo, optimización y validación de la ontología de sentimiento para el dominio de Inteligencia Artificial en Reddit.

---

## 🎯 Documentos Principales

### Análisis y Desarrollo

| Documento | Descripción | Fecha |
|-----------|-------------|-------|
| [`ANALISIS_DETALLADO_ONTOLOGIA_V04.md`](ANALISIS_DETALLADO_ONTOLOGIA_V04.md) | Análisis profundo v04: contexto, motivación, implementación completa | 2025-11-11 |
| [`MEJORAS_ONTOLOGIA_V04_RESUMEN.md`](MEJORAS_ONTOLOGIA_V04_RESUMEN.md) | Resumen ejecutivo de mejoras v04 | 2025-11-11 |
| [`FASE1_MEJORAS_COBERTURA_REPORTE.md`](FASE1_MEJORAS_COBERTURA_REPORTE.md) | Reporte Fase 1: Expansión términos (+4.5% mejora) | 2025-11-11 |

---

## 📊 Evolución de la Ontología

### Versiones Históricas

| Versión | F1-Macro | Mejora vs Baseline | Léxico | Estado |
|---------|----------|-------------------|--------|--------|
| **v04.1** | **0.6265** | **+10.82%** | **93 palabras** | ✅ **ÓPTIMA** |
| v04 (inicial) | ~0.58 | +2.6% | ~70 palabras | ⚠️ Mejorada |
| v03 | 0.5527 | -2.2% | ~50 palabras | ❌ Descartada |
| v02 | ~0.55 | -0.9% | ~40 palabras | ❌ Obsoleta |

### Progreso de Mejora

```
Baseline TF-IDF:  0.5653  ■■■■■■■■■■■■■■■■■■■■ 100.0%
v02 Ontología:    0.5500  ■■■■■■■■■■■■■■■■■■   97.3% (❌ regresión)
v03 Ontología:    0.5527  ■■■■■■■■■■■■■■■■■■   97.8% (❌ regresión)
v04 Inicial:      0.5800  ■■■■■■■■■■■■■■■■■■■■ 102.6% (✅ mejora)
v04.1 ÓPTIMA:     0.6265  ■■■■■■■■■■■■■■■■■■■■ 110.8% (✅✅ ÓPTIMA)
                                                  ↑
                                         +10.82% mejora
```

---

## 🔬 Características v04.1 (Óptima)

### Léxico Corpus-Específico
- **93 palabras totales**: 52 positivas + 41 negativas
- **Validadas manualmente** por experto del dominio IA
- **Alta frecuencia**: Mínimo 3 apariciones en corpus
- **Alta discriminación**: Score ≥ 2.0 (palabras altamente polarizadas)

### Ventana Contextual
- **±5 palabras** alrededor de término de sentimiento
- **Análisis de modificadores**: Intensificadores, negaciones, atenuadores
- **Ponderación contextual**: Ajuste de polaridad según contexto

### Features Generadas (81 total)
- **27 features de dominio**: IA, ML, Tecnología, Datos, etc.
- **18 features de sentimiento**: Polaridad contextual, scores ponderados
- **20 features de emociones**: Joy, Fear, Surprise, Anger (VAD)
- **16 features de modificadores**: Intensificadores, negaciones, atenuadores

### Cobertura
- **59.11% de posts** con detección de dominio IA (954/1,614)
- **100% de posts** enriquecidos (fallback a 0.0 para posts sin detección)
- **Sin pérdida de datos**: Strategy "fallback_complete"

---

## 🛠️ Implementación Técnica

### Documentación de Sustento

| Archivo | Descripción | Formato |
|---------|-------------|---------|
| **[`Glosario_Terminos_Ontologia.xlsx`](Glosario_Terminos_Ontologia.xlsx)** | **Definiciones ontológicas y sustento de creación** | Excel (46 KB) |
| `ontologia_rr_classes.csv` | Clases de la ontología RDF | CSV |
| `ontologia_rr_obj_props.csv` | Propiedades de objeto | CSV |
| `ontologia_rr_prefixes.csv` | Prefijos y namespaces | CSV |
| `ontologia_rr_mapeo_excel_ttl.csv` | Mapeo Excel → TTL | CSV |

**Nota:** El glosario Excel documenta la fundamentación teórica y definiciones conceptuales utilizadas para construir la ontología v04.1.

### Archivos de Ontología (OWL 2 + SKOS)

| Archivo | Descripción | Triples RDF | Ubicación |
|---------|-------------|-------------|-----------|
| `rr-core.ttl` | Estructura base de clases | ~150 | `artifacts/ENR/ontology/` |
| `rr-sentiment.ttl` | Léxico de sentimiento v04.1 | ~200 | `artifacts/ENR/ontology/` |
| `rr-domain.ttl` | Conceptos de dominio IA/Tech | ~250 | `artifacts/ENR/ontology/` |
| `rr-shapes.ttl` | Validación SHACL | ~150 | `artifacts/ENR/ontology/` |

**Total:** 750 triples RDF, 119 mappings SKOS

### Código de Enriquecimiento

| Componente | Ubicación | Función |
|------------|-----------|---------|
| **OntologyEnricher** | `src/ontology/enricher.py` | Enriquecimiento automático con v04.1 |
| **Notebook generación** | `notebooks/ENR_GLD_enrichment_01.ipynb` | Pipeline reproducible de generación |
| **Notebook validación** | `notebooks/ENR_GLD_enrichment_validation_01.ipynb` | Validación completa v05 |

---

## 📈 Resultados Clave v04.1

### Mejora por Clase

| Clase | Baseline | v04.1 Ontología | Δ F1 | Mejora |
|-------|----------|-----------------|------|--------|
| **Negativo** | 0.4040 | **0.5149** | **+0.1108** | **+27.4%** ✅ |
| **Neutro** | 0.5185 | **0.5982** | **+0.0797** | **+15.4%** ✅ |
| **Positivo** | 0.7734 | **0.7664** | **-0.0071** | **-0.9%** ⚠️ |
| **F1-Macro** | **0.5653** | **0.6265** | **+0.0611** | **+10.82%** ✅✅ |

**Análisis:**
- ✅ **Mayor beneficio en clases minoritarias** (Negativo +27%, Neutro +15%)
- ✅ **Clase positiva estable** (-0.9% insignificante)
- ✅ **Mejora macro balanceada** (+10.82%)

### Activación de Features

| Tipo de Feature | Activación Promedio | Posts Afectados |
|-----------------|---------------------|-----------------|
| **Dominio IA** | **59.11%** | 954/1,614 |
| **Sentimiento contextual** | 25-30% | ~400-500 |
| **Emociones** | 15-20% | ~240-320 |
| **Modificadores** | 10-15% | ~160-240 |
| **Activación general** | **17.95%** | - |

---

## 🔍 Proceso de Optimización

### Fase 1: Expansión de Términos (Completada)
**Objetivo:** +4.5% mejora  
**Resultado:** ✅ +10.82% mejora (supera meta 2.4x)

**Acciones:**
1. Análisis de corpus para identificar candidatos (93→150 palabras)
2. Validación manual por experto del dominio
3. Filtrado por frecuencia (≥3) y score (≥2.0)
4. Testing iterativo → **Léxico óptimo: 93 palabras**

**Descubrimiento clave:** Menos es más. 93 palabras > 108 palabras (+10.82% vs -1.62%)

### Fase 2: Optimización de Ventana (Completada)
**Pruebas realizadas:**
- ±3 palabras: F1 ~0.59 (-0.03)
- **±5 palabras: F1 0.6265 (ÓPTIMO)** ✅
- ±7 palabras: F1 ~0.56 (-0.06, ruido contextual)

**Conclusión:** Ventana ±5 es punto óptimo (contexto suficiente sin ruido)

### Fase 3: Arquitectura "Fallback Complete" (Completada)
**Problema v03:** Eliminación de posts sin ontología → Pérdida de información

**Solución v04.1:**
- ✅ **Preservar 100% de posts** (1,614/1,614)
- ✅ **Fallback explícito**: `ont_* = 0.0` para posts sin detección
- ✅ **Modelo aprende dual-mode**: Usar ontología cuando disponible, baseline cuando no

**Resultado:** +8% mejora vs v03 (por preservación de datos)

---

## 📚 Documentación Relacionada

### Documentación Técnica
- [`Documents/Technical/DOCUMENTACION_ONTOLOGIA_v04.md`](../Technical/DOCUMENTACION_ONTOLOGIA_v04.md) - Documentación técnica completa
- [`Documents/Technical/DIAGNOSTICO_ONTOLOGIA_NO_MEJORA.md`](../Technical/DIAGNOSTICO_ONTOLOGIA_NO_MEJORA.md) - Diagnóstico de problemas v02-v03
- [`Documents/Operations/USO_DATASET_ENRIQUECIDO.md`](../Operations/USO_DATASET_ENRIQUECIDO.md) - Guía de uso del dataset enriquecido

### Artifacts Generados
```
artifacts/ENR/
├── ENR_fe_gld_ontology_enricher_v01.joblib      # OntologyEnricher v04.1
├── ENR_metric_gld_tfidf_lr_v01.json             # Métricas baseline + ontología
└── ENR_config_gld_model_info_v01.json           # Configuración v04.1
```

### Dataset Final
```
data/gold/
├── gold_enriched_ontology.parquet               # Dataset enriquecido v04.1
└── gold_enriched_ontology_metadata.json         # Metadata completo
```

---

## 🎯 Lecciones Aprendidas

### ✅ Funcionó Bien
1. **Validación manual > Automatización ciega**: 93 palabras validadas > 150 candidatos automáticos
2. **Corpus-specific > Léxico genérico**: Palabras del dominio IA/Reddit > Léxico general de sentimiento
3. **Fallback strategy**: Preservar todos los datos > Filtrar por cobertura ontológica
4. **Iteración rápida**: Tests v04→v04.1→v04.2 en 2 días > Meses de fine-tuning DL

### ⚠️ Desafíos y Soluciones
1. **Problema**: v04.2 (108 palabras) empeoró rendimiento (-1.62%)
   - **Solución**: Revertir a v04.1 (93 palabras). Calidad > Cantidad
   
2. **Problema**: Ventana contextual muy amplia introduce ruido
   - **Solución**: ±5 palabras es óptimo. ±7 ya incluye contexto irrelevante
   
3. **Problema**: Bug `__init__()` no cargaba ontología automáticamente
   - **Solución**: Agregar `self.load_ontology()` al constructor

### 🚫 No Funcionó
1. ❌ **Expansión automática de léxico** (v04.2): Palabras de baja calidad perjudicaron
2. ❌ **Ventanas muy amplias** (±7): Ruido contextual contraproducente
3. ❌ **Eliminar posts sin ontología** (v03 strategy): Pérdida de información crítica

---

## 🚀 Recomendaciones Futuras

### Mejoras Potenciales (ROI bajo)
- 🔄 Fine-tuning de transformers con ontología como auxiliary task
- 🔄 Ensemble ML + DL + Ontología
- 🔄 Active learning para refinar léxico continuamente

### Mantenimiento
- ✅ **Usar v04.1 como baseline estable**
- ✅ **Notebook reproducible** para regenerar dataset con datos futuros
- ✅ **Documentación completa** para onboarding de nuevos colaboradores

---

## 📅 Cronología

- **2025-11-09**: Identificación problema v03 (regresión -2.2%)
- **2025-11-10**: Desarrollo v04 inicial (+2.6% mejora)
- **2025-11-11**: Optimización v04.1 → **+10.82% ÓPTIMA**
- **2025-11-11**: Intento v04.2 (108 palabras) → FALLIDO (-1.62%)
- **2025-11-11**: Reversión a v04.1 confirmada como óptima
- **2025-11-12**: Documentación y reorganización completa

---

**Mantenedor:** Felipe Rosero  
**Versión ontología:** v04.1 (Óptima)  
**Estado:** ✅ Producción
