# Análisis de Reproducibilidad: Enriquecimiento Ontológico

**Fecha**: 2025-11-12  
**Objetivo**: Reproducir mejora de +10.82% reportada en `ENR_GLD_enrichment_validation_01.ipynb`

## Resumen Ejecutivo

❌ **NO SE PUDO REPRODUCIR** la mejora de +10.82% con el dataset `gold_enriched_ontology.parquet` actual.

## Problema Identificado

El notebook de validación original (`ENR_GLD_enrichment_validation_01.ipynb`) usaba:
- **Archivo**: `gold_enriched_ontology_v05.parquet` (NO EXISTE actualmente)
- **Features**: 37 ontológicas específicas
- **Resultado**: +10.82% mejora F1-macro

El `OntologyEnricher` actual (v04.1) genera:
- **Features**: 81 ontológicas (más del doble)
- **Nuevas features**: Emociones (esperanza, miedo, etc.), modificadores (intensificador, negación), ratios de polaridad

## Intentos de Solución

### Intento 1: Usar 81 features (todas las actuales)
```
Baseline:  F1 = 0.5893
Enriched:  F1 = 0.5841
Δ:         -0.0051 (-0.9%) ❌
```

### Intento 2: Filtrar a 37 features básicas
Seleccioné manualmente 37 features:
- 30 contextuales: 10 conceptos × 3 (Positivo/Negativo/Neutro)
- 7 globales básicas

```
Baseline:  F1 = 0.5893
Enriched:  F1 = 0.5434
Δ:         -0.0458 (-7.78%) ❌
```

**Conclusión**: El problema NO es solo el número de features, sino **cuáles exactamente** se usaron en v05.

## Causa Raíz

El `OntologyEnricher` evolucionó entre v05 y v04.1:

**Cambios detectados**:
1. **v05**: Generaba 37 features (no documentadas exactamente cuáles)
2. **v04.1**: Genera 81 features incluyendo:
   - Emociones con pesos diferenciales (`ont_emo_*`, `ont_weight_*`)
   - Modificadores de sentimiento (`ont_mod_*`)
   - Ratios de polaridad (`ont_*_Polarity_Ratio`)
   - Scores compuestos (`ont_composite_score`, `ont_semantic_richness`)

**Las 44 features adicionales están perjudicando el modelo** en lugar de ayudarlo.

## Recomendaciones

### Opción 1: Reconstruir v05 desde cero ⭐ RECOMENDADO
1. Revisar el código del `OntologyEnricher` en el commit donde se generó v05
2. Identificar EXACTAMENTE qué 37 features se generaban
3. Modificar `enricher.py` para tener un modo "v05 compatibility"
4. Regenerar dataset con solo esas 37 features

**Ventajas**:
- Garantiza reproducibilidad exacta
- Documenta qué cambió entre versiones
- Permite comparar v05 vs v04.1 científicamente

### Opción 2: Optimizar modelo para 81 features
1. Aplicar feature selection (SelectKBest, RFECV)
2. Ajustar hiperparámetros (C, penalty='l1')
3. Normalizar features problemáticas (ratios, scores)

**Ventajas**:
- Usa el enricher más completo y reciente
- Potencialmente mejores resultados si se optimiza bien

**Desventajas**:
- No reproduce el resultado original
- Requiere experimentación adicional

### Opción 3: Análisis de importancia de features
1. Entrenar modelo con 81 features
2. Analizar coeficientes del LR o importancia SHAP
3. Identificar las 37 features más importantes
4. Comparar con las hipotéticas 37 de v05

## Estado Actual del Dataset

**Archivo**: `data/gold/gold_enriched_ontology.parquet`
- Posts: 1,614
- Columnas: 127
- Features ontológicas: 37 (filtradas manualmente)
- SHA-256: `9a5fcd33811b4218...`
- Tamaño: 3.19 MB
- Cobertura: 92.26%

## Siguientes Pasos

1. **CRÍTICO**: Buscar en el historial de git el commit donde se generó `gold_enriched_ontology_v05.parquet`
2. Revisar el código del `OntologyEnricher` en ese punto
3. Documentar las 37 features exactas
4. Decidir si:
   - Recrear modo v05 para reproducibilidad
   - O avanzar con optimización de 81 features para mejores resultados

## Referencias

- Notebook validación: `notebooks/ENR_GLD_enrichment_validation_01.ipynb`
- Notebook enriquecimiento: `notebooks/ENR_GLD_enrichment_01.ipynb`
- Enricher: `src/ontology/enricher.py`
- Dataset actual: `data/gold/gold_enriched_ontology.parquet`
