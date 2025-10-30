# Competency Questions (CQs) — Ontología de publicaciones Reddit

**Objetivo del sistema:** enriquecer y consultar publicaciones de Reddit (ES/EN) para tareas de clasificación de tema y noticia vs. opinión, con micro-lotes cada 5 minutos.

## CQs Implementadas y Validadas (SPARQL)

### CQ1: Posts por Tema SKOS
**Pregunta**: ¿Qué posts pertenecen a temas específicos Technology o TechNews?
**Query**: Utiliza skos:broader para incluir ML/AI bajo Technology
**Última ejecución**: 1,099 posts categorizados correctamente
**Diagnóstico**: Sin entradas r/None, mapeo completo validado

### CQ2: Posts por Subreddit con Control de Calidad  
**Pregunta**: ¿Cuáles son los posts de un subreddit específico con sus temas?
**Query**: Incluye diagnóstico para subreddits no mapeados
**Última ejecución**: Todos los subreddits mapeados correctamente
**Validación**: Etiquetas subreddit extraídas sin r/ prefix

### CQ3: Posts con Múltiples Filtros
**Pregunta**: ¿Qué posts cumplen criterios específicos de score y upvoteRatio?
**Query**: Score > 100 y upvoteRatio > 0.8
**Última ejecución**: Filtros aplicados correctamente
**Métricas**: Posts de alta calidad identificados exitosamente

## CQs de Diseño Original (Referencia)

### Cobertura del dominio
- CQ1-CQ3: Consultas por subreddit, dominio externo, tipo de post
- Mapeo temporal y filtros booleanos

### Tematización SKOS
- CQ4-CQ6: Consultas por tema, métricas de engagement por tema
- Distribución subreddit→topic validada

### Calidad y engagement
- CQ7-CQ8: Alto engagement, dominios externos por score
- Métricas de calidad implementadas

### Género periodístico
- CQ9-CQ10: Clasificación NewsItem vs Opinion
- Reglas SWRL para inferencia de tipos

### Trazabilidad
- CQ11-CQ12: Proveniencia de micro-lotes, auditoría de cobertura
- Sistema de trazabilidad para validación

## Validación de Implementación

**Estado**: ✅ 3 CQs principales implementadas y validadas
**Cobertura**: 100% de posts procesados con tema y tipo
**Diagnósticos**: Sin r/None, mapeo completo, extracción correcta
**Próximos pasos**: Implementar CQs temporales y de proveniencia según necesidad del sistema

> Las CQs validadas aseguran funcionalidad core de la ontología sobre `data/gold/rdf/instances/posts/posts.ttl`.