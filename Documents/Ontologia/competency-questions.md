# Competency Questions (CQs) — Ontología de publicaciones Reddit

**Objetivo del sistema:** enriquecer y consultar publicaciones de Reddit (ES/EN) para tareas de clasificación de tema y noticia vs. opinión, con micro-lotes cada 5 minutos.

## CQs de cobertura del dominio
CQ1. ¿Qué posts pertenecen a un subreddit dado (p. ej., r/technology) publicados en un intervalo de tiempo [t0, t1]?  
CQ2. ¿Qué posts enlazan a un dominio externo específico (p. ej., reuters.com) en [t0, t1]?  
CQ3. ¿Cuáles son los posts con `hasPostType = VideoPost` y `isAdult = false`?

## CQs de tematización (SKOS/Topic)
CQ4. ¿Qué posts tienen `hasTopic = Technology` y `score > X` en la última semana?  
CQ5. ¿Qué temas (Topic) concentran mayor `commentCount` promedio por día?  
CQ6. ¿Qué subreddits aportan más posts a cada Topic (distribución subreddit→topic)?

## CQs de calidad/engagement
CQ7. ¿Qué posts cumplen “alto engagement” (p. ej., `upvoteRatio ≥ 0.95` y `commentCount ≥ 100`)?  
CQ8. ¿Qué dominios externos se asocian a posts de mayor `score` dentro de `WorldNews`?

## CQs de género periodístico (calidad)
CQ9. ¿Qué posts están tipificados como `NewsItem` (ver reglas por dominio/subreddit) en [t0, t1]?  
CQ10. ¿Qué posts están tipificados como `Opinion` y en qué subreddits aparecen más?

## CQs de trazabilidad/proveniencia
CQ11. ¿Qué posts fueron generados (PROV) en el micro-lote `BatchIngestion = X` y con qué timestamp?  
CQ12. ¿Qué porcentaje de posts de un micro-lote carecen de `hasPostType` o `hasTopic` (para auditoría de cobertura)?

> Estas CQs guían restricciones, reglas e índices. Se validarán con consultas SPARQL sobre `data/gold/rdf/instances/posts/posts.ttl`.