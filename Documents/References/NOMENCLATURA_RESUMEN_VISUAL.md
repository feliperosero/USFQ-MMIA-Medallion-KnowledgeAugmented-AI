# ✅ Nomenclatura de Artifacts - Resumen Visual

```
                    NOMENCLATURA ESTÁNDAR IMPLEMENTADA
                    =====================================

┌─────────────────────────────────────────────────────────────────────┐
│                         FORMATO GENERAL                             │
│                                                                     │
│  {ENFOQUE}_{CATEGORIA}_{LAYER}_{NOMBRE}_{VERSION}.{EXT}            │
│                                                                     │
│  Ejemplo: ENR_model_gld_tfidf_lr_v01.joblib                         │
│           │   │     │   │        │   └─ Extensión                   │
│           │   │     │   │        └───── Versión                     │
│           │   │     │   └────────────── Nombre                      │
│           │   │     └────────────────── Layer (slv/gld)             │
│           │   └──────────────────────── Categoría                   │
│           └──────────────────────────── Enfoque                     │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                      PREFIJOS DE ENFOQUE                            │
├─────────┬───────────────┬─────────────────────────────────────────┤
│ PREFIJO │  SIGNIFICADO  │             DESCRIPCIÓN                 │
├─────────┼───────────────┼─────────────────────────────────────────┤
│  BSL    │  Baseline     │ Sin enriquecimiento ontológico          │
│  ENR    │  Enriched     │ Con 37 features ontológicas RRO         │
│  CMP    │  Comparison   │ Comparaciones BSL vs ENR                │
│  GEN    │  Generic      │ Artifacts compartidos                   │
│  SUM    │  Summary      │ Resúmenes ejecutivos                    │
│  EXP    │  Experimental │ Pruebas temporales                      │
└─────────┴───────────────┴─────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                    CATEGORÍAS DE ARTIFACTS                          │
├───────────┬──────────────────────────────────────────────────────┤
│ CATEGORÍA │                   DESCRIPCIÓN                        │
├───────────┼──────────────────────────────────────────────────────┤
│  model    │ Modelos ML/DL entrenados (.joblib, .pt)              │
│  vec      │ Vectorizadores (TF-IDF, Word2Vec)                    │
│  fe       │ Feature Engineering (extractores, enriquecedores)    │
│  pipeline │ Pipelines completos sklearn                          │
│  metric   │ Métricas y evaluaciones (.json)                      │
│  config   │ Configuraciones y metadatos                          │
│  split    │ Índices train/val/test (.joblib, .npy)               │
│  data     │ Léxicos, vocabularios, datasets (.csv, .json)        │
│  viz      │ Visualizaciones (.png, .pdf, .html)                  │
└───────────┴──────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│               ESTRUCTURA JERÁRQUICA DE DIRECTORIOS                  │
│                                                                     │
│  artifacts/                                                         │
│  ├── BSL/                    ✅ Baseline (sin ontología)            │
│  │   ├── models/                                                    │
│  │   ├── vectorizers/                                               │
│  │   ├── feature_engineering/                                       │
│  │   ├── pipelines/                                                 │
│  │   ├── metrics/                                                   │
│  │   ├── configs/                                                   │
│  │   ├── splits/                                                    │
│  │   ├── data/                                                      │
│  │   └── viz/                                                       │
│  │                                                                  │
│  ├── ENR/                    ✅ Enriched (con ontología)            │
│  │   ├── models/                                                    │
│  │   ├── vectorizers/                                               │
│  │   ├── feature_engineering/                                       │
│  │   ├── pipelines/                                                 │
│  │   ├── metrics/                                                   │
│  │   ├── configs/                                                   │
│  │   ├── splits/                                                    │
│  │   ├── data/                                                      │
│  │   └── viz/                                                       │
│  │                                                                  │
│  ├── CMP/                    ✅ Comparaciones BSL vs ENR            │
│  │   ├── metrics/                                                   │
│  │   └── viz/                                                       │
│  │                                                                  │
│  ├── SHARED/                 ✅ Artifacts compartidos               │
│  │   ├── configs/                                                   │
│  │   └── splits/                                                    │
│  │                                                                  │
│  ├── EXPERIMENTAL/           ✅ Pruebas temporales                  │
│  │   └── (subdirectorios variables)                                │
│  │                                                                  │
│  └── [artifacts legacy]      ⚠️  Mantenidos sin cambios             │
│      ├── model_lr_enriched.joblib                                  │
│      ├── metrics_baseline.json                                     │
│      └── ... (33 artifacts)                                        │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                      USO EN CÓDIGO PYTHON                           │
│                                                                     │
│  from src.utils.artifact_paths import get_baseline_manager         │
│  import joblib                                                      │
│                                                                     │
│  # Crear manager para baseline                                     │
│  apm = get_baseline_manager(layer="gld", version="v01")            │
│                                                                     │
│  # Generar paths automáticamente                                   │
│  model_path = apm.model("tfidf_lr")                                │
│  # → artifacts/BSL/models/BSL_model_gld_tfidf_lr_v01.joblib         │
│                                                                     │
│  vec_path = apm.vectorizer("tfidf")                                │
│  # → artifacts/BSL/vectorizers/BSL_vec_gld_tfidf_v01.joblib         │
│                                                                     │
│  metric_path = apm.metric("performance")                           │
│  # → artifacts/BSL/metrics/BSL_metric_gld_performance_v01.json      │
│                                                                     │
│  # Guardar artifacts                                               │
│  joblib.dump(model, model_path)                                    │
│  joblib.dump(vectorizer, vec_path)                                 │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                    EJEMPLOS POR NOTEBOOK                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  📓 BSL_ML_gld_tfidf_lr_01.ipynb (Baseline)                         │
│  ├── BSL_model_gld_tfidf_lr_v01.joblib        # Modelo LR          │
│  ├── BSL_vec_gld_tfidf_v01.joblib             # Vectorizador       │
│  ├── BSL_metric_gld_performance_v01.json      # Métricas           │
│  ├── BSL_config_gld_label_map_v01.json        # Labels             │
│  └── BSL_data_gld_lexicon_ir_v01.csv          # Léxico IR          │
│                                                                     │
│  📓 ENR_ML_gld_tfidf_lr_01.ipynb (Enriched)                         │
│  ├── ENR_model_gld_tfidf_lr_v01.joblib        # Modelo enriquecido │
│  ├── ENR_pipeline_gld_tfidf_lr_v01.joblib     # Pipeline completo  │
│  ├── ENR_fe_gld_ontology_extractor_v01.joblib # Extractor          │
│  ├── ENR_vec_gld_tfidf_v01.joblib             # Vectorizador       │
│  ├── ENR_metric_gld_performance_v01.json      # Métricas           │
│  └── CMP_metric_gld_bsl_vs_enr_v01.json       # Comparación        │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                        VERSIONAMIENTO                               │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ✅ INCREMENTAR versión cuando:                                     │
│     • Cambian hiperparámetros del modelo                            │
│     • Se modifica el dataset de entrenamiento                       │
│     • Se agregan/eliminan features                                  │
│     • Cambia la arquitectura del modelo                             │
│                                                                     │
│  ❌ NO incrementar versión cuando:                                  │
│     • Solo cambias el nombre del archivo                            │
│     • Mueves el archivo a otro directorio                           │
│     • Actualizas documentación                                      │
│                                                                     │
│  Ejemplo de evolución:                                              │
│     BSL_model_gld_tfidf_lr_v01.joblib    # Primera versión          │
│     BSL_model_gld_tfidf_lr_v02.joblib    # Hiperparámetros          │
│     BSL_model_gld_tfidf_lr_v03.joblib    # Regularización L1        │
│     BSL_model_gld_svm_v01.joblib         # Nuevo algoritmo          │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                    ESTADO DE IMPLEMENTACIÓN                         │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ✅ Estructura jerárquica creada     (45 subdirectorios)            │
│  ✅ Módulo Python implementado       (artifact_paths.py)            │
│  ✅ Notebooks configurados           (2 notebooks con ejemplos)     │
│  ✅ Documentación completa           (4 documentos, 2000+ líneas)   │
│  ✅ README.md actualizado            (sección de nomenclatura)      │
│  ⚠️  Artifacts actuales mantenidos   (33 archivos sin cambios)      │
│                                                                     │
│  📊 MÉTRICAS:                                                       │
│     • Directorios creados:    45                                    │
│     • Archivos Python:        2                                     │
│     • Notebooks actualizados: 2                                     │
│     • Documentos creados:     4                                     │
│     • Líneas de código:       ~600                                  │
│     • Líneas de docs:         ~2000                                 │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                      PRÓXIMOS PASOS                                 │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  1. Probar módulo de utilidades:                                    │
│     python src/utils/artifact_paths.py                              │
│                                                                     │
│  2. Usar en próximo experimento:                                    │
│     from src.utils.artifact_paths import get_enriched_manager       │
│                                                                     │
│  3. Commit de cambios:                                              │
│     git add src/utils/ notebooks/ README.md *.md                    │
│     git commit -m "feat: nomenclatura estándar para artifacts"      │
│                                                                     │
│  4. (Futuro) Migrar artifacts antiguos:                             │
│     python scripts/migrate_artifacts.py --dry-run                   │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                      REFERENCIAS RÁPIDAS                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  📚 Documentación:                                                  │
│     • NOMENCLATURA_ARTIFACTS_PROPUESTA.md  (propuesta completa)     │
│     • artifacts/NOMENCLATURA_README.md     (guía práctica)          │
│     • README.md                            (sección dedicada)       │
│     • IMPLEMENTACION_NOMENCLATURA_COMPLETADA.md (este resumen)      │
│                                                                     │
│  💻 Código:                                                         │
│     • src/utils/artifact_paths.py                                   │
│     • notebooks/BSL_ML_gld_tfidf_lr_01.ipynb (ejemplos BSL)         │
│     • notebooks/ENR_ML_gld_tfidf_lr_01.ipynb (ejemplos ENR)         │
│                                                                     │
│  🔍 Comandos útiles:                                                │
│     # Ver estructura                                                │
│     tree artifacts/ -d -L 2                                         │
│                                                                     │
│     # Buscar por enfoque                                            │
│     ls artifacts/BSL/**/*                                           │
│     ls artifacts/ENR/**/*                                           │
│                                                                     │
│     # Buscar por categoría                                          │
│     ls artifacts/*/models/*                                         │
│     ls artifacts/*/metrics/*                                        │
└─────────────────────────────────────────────────────────────────────┘

                    ✅ IMPLEMENTACIÓN COMPLETADA
                    Fecha: 3 de Noviembre, 2025
                    Autor: Felipe Rosero - Tesis USFQ
```
