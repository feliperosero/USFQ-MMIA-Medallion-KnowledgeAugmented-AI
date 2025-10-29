# 🌳 COMPARACIÓN DE ÁRBOLES: ACTUAL vs PROPUESTO

## Árbol ACTUAL (resumido)

```
tesis-analisis-sentimantal-reddit-v2/
│
├── 📄 README.md (existente, necesita actualización)
├── 📄 Makefile
├── 📄 requirements.txt
├── 📄 activate_env*.sh (2 archivos)
├── 📄 verify_setup.py
├── 📄 validate_ingest_process.py
│
├── 📂 .venv/ (ignorar)
├── 📂 .git/ (ignorar)
├── 📂 .vscode/
│
├── 📂 artifacts/
│   ├── 📄 *.joblib, *.json, *.npy (67 archivos)
│   ├── 📂 artifacts/
│   ├── 📂 checkpoints/
│   └── 📂 gold/
│
├── 📂 data/
│   ├── 📂 bronze/ (+ 10 subcarpetas de subreddits)
│   ├── 📂 gold/ (features/, rdf/)
│   ├── 📂 silver/ (artifacts/)
│   ├── 📂 labels/
│   └── 📂 reports/
│
├── 📂 Documents/ ⚠️ DESORGANIZADO
│   ├── 📄 ARQUITECTURA_Y_ENRIQUECIMIENTO_ONTOLOGICO.md (1405 líneas)
│   ├── 📄 ENVIRONMENT_SETUP.md
│   ├── 📄 Estrategias_Filtrado_IA_Analisis_Comparativo.md
│   ├── 📄 Estructura de datos.md
│   ├── 📄 PROBLEMA_PREDICCION_BASELINE.md
│   ├── 📄 TROUBLESHOOTING_TERMINAL.md
│   ├── 📂 Ontologia/ ⚠️ DUPLICADO
│   │   ├── 📄 competency-questions.md
│   │   ├── 📄 conceptual-model.md
│   │   ├── 📄 Estrategia_ontología.md
│   │   ├── 📄 evaluation-results.md
│   │   └── 📄 ONTOLOGY_CHECKLIST.md
│   └── 📂 Ontology/ ⚠️ DUPLICADO
│       └── 📄 README_ONTOLOGY.md
│
├── 📂 logs/
├── 📂 models/
│   └── 📂 gold/
│
├── 📂 notebooks/
│   ├── 📓 01_silver_dataset_analysis.ipynb
│   ├── 📓 01_gold_baseline_ir_tfidf_v2.ipynb
│   ├── 📓 02_gold_enriched_ir_tfidf.ipynb
│   ├── 📓 02_gold_enriched_sentiment.ipynb
│   ├── 📓 03_gold_ontology_viz.ipynb
│   ├── 📓 04_silver_sentimiento_dl.ipynb
│   ├── 📄 EJECUCION_COMPLETADA.md ⚠️ TEMPORAL
│   ├── 📄 ONTOLOGY_VIZ_README.md ⚠️ MAL UBICADO
│   └── 📂 lightning_logs/ ⚠️ LOGS VIEJOS
│       ├── version_0/
│       ├── version_1/
│       ├── version_2/
│       ├── version_3/
│       ├── version_4/
│       └── version_5/
│
├── 📂 outputs/
│   └── 📂 ontology_viz/
│       ├── 📄 README.md
│       └── 📄 VALIDACION_RESULTADOS.md
│
├── 📂 reports/
│   ├── 📄 eval_enriched_vs_baseline.md
│   ├── 📄 README.md
│   ├── 📄 duplicados_silver.csv
│   ├── 📄 qa_similares_demo.csv
│   └── 📂 outputs/
│
├── 📂 src/ (código fuente, sin cambios)
│   ├── 📂 features/
│   ├── 📂 ontology/
│   │   ├── 📂 diccionarios/
│   │   └── 📂 ontology_protege/ ⚠️ CONTIENE 8 .MD
│   │       ├── 📄 CHANGELOG_RRO_2025-10-28.md
│   │       ├── 📄 INDEX.md
│   │       ├── 📄 README.md
│   │       ├── 📄 RESUMEN_EJECUTIVO.md
│   │       ├── 📄 VALIDATION_GUIDE.md
│   │       ├── 📂 validation_reports/
│   │       └── *.owl, *.ttl, *.shacl (archivos ontológicos)
│   ├── 📂 quality/
│   └── 📂 schemas/
│
└── ⚠️ 19 archivos .DS_Store dispersos (macOS metadata)
```

---

## Árbol PROPUESTO (reorganizado)

```
tesis-analisis-sentimantal-reddit-v2/
│
├── 📄 README.md ✨ ACTUALIZADO (funcional + técnico + arquitectura)
├── 📄 Makefile
├── 📄 requirements.txt
├── 📄 .gitignore ✨ ACTUALIZADO (ignorar .DS_Store)
├── 📄 activate_env*.sh (2 archivos)
├── 📄 verify_setup.py
├── 📄 validate_ingest_process.py
│
├── 📂 .venv/ (ignorar)
├── 📂 .git/ (ignorar)
├── 📂 .vscode/
│
├── 📂 Documents/ ✨ REORGANIZADO Y CATEGORIZADO
│   │
│   ├── 📂 Functional/ ✨ NUEVO (Requerimientos y casos de uso)
│   │   ├── 📄 PROBLEMA_PREDICCION_BASELINE.md
│   │   └── 📄 use-cases.md ✨ NUEVO
│   │
│   ├── 📂 Technical/ ✨ NUEVO (Diseño, esquemas, ontología)
│   │   ├── 📄 data-schemas.md (renombrado de "Estructura de datos.md")
│   │   ├── 📄 filtrado-estrategias.md (renombrado)
│   │   └── 📂 Ontology/ ✨ CONSOLIDADO (Ontologia + Ontology)
│   │       ├── 📄 README.md (índice unificado)
│   │       ├── 📄 competency-questions.md
│   │       ├── 📄 conceptual-model.md
│   │       ├── 📄 estrategia.md
│   │       ├── 📄 evaluation-results.md
│   │       ├── 📄 checklist.md
│   │       └── 📂 Protege/ ✨ SEPARADO (docs Protégé específicas)
│   │           ├── 📄 CHANGELOG_RRO_2025-10-28.md
│   │           ├── 📄 INDEX.md
│   │           ├── 📄 README.md
│   │           ├── 📄 RESUMEN_EJECUTIVO.md
│   │           ├── 📄 VALIDATION_GUIDE.md
│   │           └── 📂 validation_reports/
│   │
│   ├── 📂 Architecture/ ✨ NUEVO (Diagramas y topología)
│   │   ├── 📄 architecture-overview.md ✨ NUEVO (Mermaid C4)
│   │   ├── 📄 arquitectura-detallada.md (1405 líneas)
│   │   ├── 📄 sequence-core-flows.md ✨ NUEVO (Mermaid)
│   │   └── 📄 deployment.md ✨ NUEVO
│   │
│   ├── 📂 Operations/ ✨ NUEVO (Deploy, CI/CD, troubleshooting)
│   │   ├── 📄 environment-setup.md
│   │   ├── 📄 troubleshooting.md
│   │   └── 📄 testing-guide.md ✨ NUEVO
│   │
│   └── 📂 References/ ✨ NUEVO (Glosario, papers, licencias)
│       ├── 📄 glossary.md ✨ NUEVO
│       ├── 📄 bibliography.md ✨ NUEVO
│       └── 📄 LICENSE (mantener/crear)
│
├── 📂 Deprecated/ ✨ NUEVO (temporales y obsoletos)
│   ├── 📄 INDEX.md ✨ NUEVO (registro origen→destino)
│   ├── 📂 MacOS_Metadata/
│   │   └── 📄 .DS_Store (19 archivos archivados)
│   ├── 📂 Notebooks/
│   │   └── 📄 EJECUCION_COMPLETADA_2025-10-29.md
│   └── 📂 Training_Logs/
│       └── 📂 lightning_logs_2025-10-29/
│           ├── version_0/
│           ├── version_1/
│           ├── version_2/
│           ├── version_3/
│           ├── version_4/
│           └── version_5/
│
├── 📂 artifacts/ ✅ SIN CAMBIOS
├── 📂 data/ ✅ SIN CAMBIOS
├── 📂 logs/ ✅ SIN CAMBIOS
├── 📂 models/ ✅ SIN CAMBIOS
│
├── 📂 notebooks/ ✅ LIMPIO (solo notebooks activos)
│   ├── 📓 01_silver_dataset_analysis.ipynb
│   ├── 📓 01_gold_baseline_ir_tfidf_v2.ipynb
│   ├── 📓 02_gold_enriched_ir_tfidf.ipynb
│   ├── 📓 02_gold_enriched_sentiment.ipynb
│   ├── 📓 03_gold_ontology_viz.ipynb
│   └── 📓 04_silver_sentimiento_dl.ipynb
│
├── 📂 outputs/
│   └── 📂 ontology_viz/
│       ├── 📄 README.md
│       ├── 📄 ONTOLOGY_VIZ_README.md ✨ MOVIDO DESDE notebooks/
│       └── 📄 VALIDACION_RESULTADOS.md
│
├── 📂 reports/ ✅ SIN CAMBIOS
│
└── 📂 src/ ✅ SIN CAMBIOS (código fuente intacto)
    ├── 📂 features/
    ├── 📂 ontology/
    │   ├── 📂 diccionarios/
    │   └── 📂 ontology_protege/ ✅ SOLO OWL/TTL/SHACL (docs movidos)
    ├── 📂 quality/
    └── 📂 schemas/
```

---

## 📊 ESTADÍSTICAS DE CAMBIOS

| Categoría | Antes | Después | Cambio |
|-----------|-------|---------|--------|
| **Archivos .md en Documents/** | 7 (raíz) + 6 (subcarpetas) = **13** | **0 en raíz**, todos categorizados | ✅ Organizados |
| **Duplicados Ontologia/Ontology** | **2 carpetas** separadas | **1 carpeta** unificada | ✅ Consolidado |
| **Docs en src/ontology/** | **8 archivos .md** | **0** (movidos a Documents/) | ✅ Separados |
| **Archivos .DS_Store** | **19 dispersos** | **0** (archivados) | ✅ Limpio |
| **Logs temporales en notebooks/** | **7 carpetas** lightning_logs | **0** (archivados) | ✅ Limpio |
| **READMEs dispersos** | **4 READMEs** en ubicaciones distintas | **Consolidados** por contexto | ✅ Unificado |
| **Documentos nuevos creados** | — | **7 nuevos** (architecture, testing, glossary, etc.) | ✨ Completo |

---

## 🔄 FLUJO DE MOVIMIENTOS

### Fase 1: Crear estructura (commit 2)
```
Documents/
├── Functional/
├── Technical/Ontology/Protege/
├── Architecture/
├── Operations/
└── References/

Deprecated/
├── MacOS_Metadata/
├── Notebooks/
└── Training_Logs/
```

### Fase 2: Mover documentación (commit 3)
```
Documents/ARQUITECTURA_Y_ENRIQUECIMIENTO_ONTOLOGICO.md
  → Documents/Architecture/arquitectura-detallada.md

Documents/ENVIRONMENT_SETUP.md
  → Documents/Operations/environment-setup.md

Documents/Estructura de datos.md
  → Documents/Technical/data-schemas.md

... (30 movimientos)
```

### Fase 3: Archivar temporales (commit 4)
```
./**/.DS_Store (19 archivos)
  → Deprecated/MacOS_Metadata/

notebooks/EJECUCION_COMPLETADA.md
  → Deprecated/Notebooks/EJECUCION_COMPLETADA_2025-10-29.md

notebooks/lightning_logs/
  → Deprecated/Training_Logs/lightning_logs_2025-10-29/
```

### Fase 4: Crear nuevos docs (commit 5)
```
✨ Documents/Architecture/architecture-overview.md (Mermaid C4)
✨ Documents/Architecture/sequence-core-flows.md (Mermaid secuencias)
✨ Documents/Architecture/deployment.md
✨ Documents/Operations/testing-guide.md
✨ Documents/References/glossary.md
✨ Documents/References/bibliography.md
✨ Deprecated/INDEX.md
```

### Fase 5: Actualizar README.md y enlaces (commit 6)
```
README.md
  ← Agregar secciones de arquitectura
  ← Actualizar enlaces a Documents/
  ← Agregar diagrama Mermaid
  ← Referenciar docs específicas
```

---

## 🎯 BENEFICIOS DE LA REORGANIZACIÓN

### Antes (ACTUAL):
- ❌ 13 archivos .md en Documents/ sin categorización
- ❌ Duplicación Ontologia/ vs Ontology/
- ❌ Docs mezclados con código en src/ontology/
- ❌ 19 .DS_Store en git (basura)
- ❌ Logs temporales en notebooks/
- ❌ Sin arquitectura visual (Mermaid)
- ❌ README.md básico sin enlaces organizados

### Después (PROPUESTO):
- ✅ Documentación categorizada (Functional/Technical/Architecture/Operations/References)
- ✅ Cero duplicados (Ontology consolidado)
- ✅ Docs separados de código (src/ solo código)
- ✅ Cero basura en git (.DS_Store archivados)
- ✅ Deprecated/ con INDEX.md rastreando todo
- ✅ Arquitectura visual en Mermaid (C4 + secuencias)
- ✅ README.md completo con navegación clara

---

## 📈 IMPACTO EN ONBOARDING

### Antes:
1. Clonar repo
2. ❓ "¿Dónde está la arquitectura?"
3. ❓ "¿Cuál README de ontología uso? ¿Ontologia o Ontology?"
4. ❓ "¿Cómo corro tests?"
5. ❓ "¿Qué son estos 19 .DS_Store?"
6. Leer 7 docs dispersos para entender el proyecto

### Después:
1. Clonar repo
2. ✅ Abrir README.md → arquitectura Mermaid + enlaces claros
3. ✅ Click en `Documents/Architecture/` → diagramas completos
4. ✅ Click en `Documents/Operations/testing-guide.md` → saber cómo testear
5. ✅ Navegar `Documents/Technical/Ontology/` → todo consolidado
6. ✅ `make all_once` → pipeline funciona sin documentación extra

**Tiempo de onboarding estimado:** De ~2 horas a **~15 minutos**.

---

**FIN DE COMPARACIÓN**

✅ Árbol propuesto listo para revisión.  
🔄 Esperando confirmación para aplicar cambios.
