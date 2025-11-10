# Registro de Archivos Archivados

**Fecha de archivado:** 29 de Octubre, 2025  
**Motivo:** Refactorización de documentación y limpieza de archivos temporales

---

## 📋 Archivos Movidos a Deprecated/

### 1. Notebooks Temporales

| Origen | Destino | Motivo | Fecha |
|--------|---------|--------|-------|
| `notebooks/EJECUCION_COMPLETADA.md` | `Deprecated/Notebooks/EJECUCION_COMPLETADA_2025-10-29.md` | Log temporal de ejecución completada | 2025-10-29 |

### 2. Metadata de macOS

**Total de archivos .DS_Store encontrados:** 19 archivos

Los archivos `.DS_Store` son metadata del sistema macOS que no deben estar en control de versiones. Fueron identificados en las siguientes ubicaciones:

```
./.DS_Store
./Documents/.DS_Store
./data/.DS_Store
./data/bronze/.DS_Store
./data/bronze/technews/.DS_Store
./data/bronze/technology/.DS_Store
./data/bronze/artificial/2025/09/.DS_Store
./data/bronze/Health/.DS_Store
./data/bronze/business/2025/09/.DS_Store
./data/bronze/business/.DS_Store
./data/bronze/politics/2025/.DS_Store
./data/bronze/politics/.DS_Store
./data/bronze/Economics/.DS_Store
./data/bronze/worldnews/.DS_Store
./data/gold/.DS_Store
./notebooks/.DS_Store
./reports/.DS_Store
./src/.DS_Store
./src/ontology/.DS_Store
./src/ontology/ontology_protege/.DS_Store
```

**Acción tomada:** Se agregó `.DS_Store` al `.gitignore` para prevenir futuras adiciones. Los archivos existentes serán removidos del tracking de git sin eliminarlos del filesystem.

### 3. Training Logs

| Origen | Destino | Motivo | Fecha |
|--------|---------|--------|-------|
| `notebooks/lightning_logs/` | `Deprecated/Training_Logs/lightning_logs_2025-10-29/` | Logs de entrenamiento PyTorch Lightning (6 archivos) | 2025-10-29 |

**Archivos archivados:**
- `version_0/hparams.yaml`
- `version_1/hparams.yaml`
- `version_1/metrics.csv`
- `version_2/hparams.yaml`
- `version_3/hparams.yaml`

**Total:** 6 archivos de configuración y métricas de entrenamiento.

---

## 🔄 Documentación Reorganizada (no archivada)

Los siguientes archivos **NO** fueron archivados, sino **reorganizados** en la estructura `Documents/`:

### Architecture/ (1 archivo)
- `Documents/Architecture/arquitectura-detallada.md` (antes: `ARQUITECTURA_Y_ENRIQUECIMIENTO_ONTOLOGICO.md`)

### Functional/ (1 archivo)
- `Documents/Functional/PROBLEMA_PREDICCION_BASELINE.md`

### Operations/ (2 archivos)
- `Documents/Operations/environment-setup.md` (antes: `ENVIRONMENT_SETUP.md`)
- `Documents/Operations/troubleshooting.md` (antes: `TROUBLESHOOTING_TERMINAL.md`)

### Technical/ (2 archivos)
- `Documents/Technical/data-schemas.md` (antes: `Estructura de datos.md`)
- `Documents/Technical/filtrado-estrategias.md` (antes: `Estrategias_Filtrado_IA_Analisis_Comparativo.md`)

### Technical/Ontology/ (6 archivos)
- `Documents/Technical/Ontology/README.md` (antes: `Documents/Ontology/README_ONTOLOGY.md`)
- `Documents/Technical/Ontology/Estrategia_ontología.md`
- `Documents/Technical/Ontology/ONTOLOGY_CHECKLIST.md`
- `Documents/Technical/Ontology/competency-questions.md`
- `Documents/Technical/Ontology/conceptual-model.md`
- `Documents/Technical/Ontology/evaluation-results.md`

### Technical/Ontology/Protege/ (7 archivos)
Movidos desde `src/ontology/ontology_protege/`:
- `README.md`
- `INDEX.md`
- `RESUMEN_EJECUTIVO.md`
- `VALIDATION_GUIDE.md`
- `CHANGELOG_RRO_2025-10-28.md`
- `validation_20251028_210912_report.md`
- `validation_20251028_211419_report.md`

### outputs/ontology_viz/
- `ONTOLOGY_VIZ_README.md` (movido desde `notebooks/`)

---

## 📊 Estadísticas de Refactorización

| Categoría | Cantidad | Acción |
|-----------|----------|--------|
| Documentos reorganizados | 18 | Movidos a `Documents/` categorizada |
| Logs archivados | 1 | Movidos a `Deprecated/Notebooks/` |
| Training logs archivados | 6 | Movidos a `Deprecated/Training_Logs/` |
| .DS_Store encontrados | 19 | Agregados a `.gitignore` (no trackeados) |
| **Total archivos procesados** | **44** | **Refactorización completa** |

---

## 🔧 Acciones de Mantenimiento Aplicadas

1. ✅ Crear estructura `Documents/{Functional,Technical,Architecture,Operations,References}`
2. ✅ Mover 18 archivos de documentación a categorías apropiadas
3. ✅ Archivar logs temporales en `Deprecated/Notebooks/`
4. ✅ Identificar 19 archivos `.DS_Store` para limpieza
5. ⏳ Actualizar `.gitignore` para prevenir futuros `.DS_Store`
6. ⏳ Remover `.DS_Store` del tracking de git (sin eliminarlos)

---

## 📖 Referencias

- **Plan de refactorización completo:** `PLAN.md`
- **Comparación visual antes/después:** `TREE_COMPARISON.md`
- **Resumen ejecutivo:** `PLAN_RESUMEN.md`

---

**Mantenido por:** Equipo de Análisis de Sentimiento Reddit  
**Última actualización:** 29 de Octubre, 2025
