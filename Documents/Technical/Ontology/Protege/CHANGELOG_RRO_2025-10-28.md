# Changelog - Correcciones RRO (Reddit Research Ontology)
**Fecha**: 2025-10-28  
**Ejecutado por**: GitHub Copilot (Claude 4.5)  
**Base**: Informe de validación ontológica

---

## ✅ Correcciones CRÍTICAS (nivel Alto)

### 1. **ConceptScheme inconsistente** → `rr-shapes.ttl`
- **Problema**: Placeholder `rrdom:TechSci` en constraint SPARQL
- **Solución**: Reemplazado por el IRI real `rrdom:ContextoCienciaTecnologia`
- **Línea afectada**: constraint SPARQL de `rr:trataSobre/rr:perteneceDominio`

### 2. **Conceptos SKOS sin `skos:inScheme`** → `rr-domain.ttl`
- **Problema**: `rrdom:Contexto` y `rrdom:TecnologiaIA` sin relación al esquema
- **Solución**: Agregado `skos:inScheme rrdom:ContextoCienciaTecnologia` a ambos conceptos
- **Justificación**: Son topConcepts del esquema y deben declararlo explícitamente

### 3. **Propiedades obligatorias ausentes en SHACL** → `rr-shapes.ttl`
- **Problema**: Sin validación de autor y subreddit
- **Solución**: Agregados dos `sh:property` en `rr:PostShape`:
  - `rr:publicadoPor` → `sh:minCount 1`, `sh:maxCount 1`, `sh:class rr:Author`, `sh:nodeKind sh:IRI`
  - `rr:enSubreddit` → `sh:minCount 1`, `sh:class rr:Subreddit`, `sh:nodeKind sh:IRI`

---

## ✅ Mejoras RECOMENDADAS (nivel Medio)

### 4. **Regla de longitud demasiado estricta** → `rr-shapes.ttl`
- **Cambio**: `sh:severity sh:Warning` agregado a la validación de `rr:longitudTexto`
- **Impacto**: Posts con texto <40 caracteres ahora generan Warning (no Violation)

### 5. **Doble modelado de sentimientos (punning)** → `rr-core.ttl`, `rr-sentiment.ttl`
- **Problema**: `rrsent:Positivo`, `rrsent:Neutro`, `rrsent:Negativo` declarados como clase E individuo
- **Solución**:
  - Eliminadas declaraciones `rdf:type owl:Class` en `rr-core.ttl`
  - Eliminada restricción `owl:AllDisjointClasses` en `rr-core.ttl`
  - Mantenidos SOLO como individuos (`rrsent:Sentiment`, `skos:Concept`) en `rr-sentiment.ttl`

### 6. **Clave única y validación de identificador**
#### a) `rr-core.ttl`
- **Agregado**: `owl:hasKey ( rr:identificador )` a la clase `rr:Post`
- **Efecto**: OWL reconoce que dos Posts con mismo identificador son la misma entidad

#### b) `rr-shapes.ttl`
- **Agregado patrón**: `sh:pattern "^[0-9a-z]+$"`
- **Agregado**: `sh:minCount 1`, `sh:maxCount 1`
- **Mensaje actualizado**: "rr:identificador debe ser alfanumérico base36."

### 7. **Consistencia entre etiqueta y probabilidades** → `rr-shapes.ttl`
- **Agregado constraint SPARQL**:
  ```sparql
  PREFIX rr:     <http://wfrp.ia/ontologia/ia-sentimiento#>
  PREFIX rrsent: <http://wfrp.ia/sentimiento/core#>
  SELECT $this WHERE {
    $this rr:probPos ?pp ; rr:probNeu ?pn ; rr:probNeg ?pg ; rr:etiquetaSentimiento ?lbl .
    BIND(
      IF(?pp >= ?pn && ?pp >= ?pg, rrsent:Positivo,
         IF(?pn >= ?pp && ?pn >= ?pg, rrsent:Neutro, rrsent:Negativo)
      ) AS ?expected
    )
    FILTER(?lbl != ?expected)
  }
  ```
- **Objetivo**: Detectar Posts donde `etiquetaSentimiento` no corresponde a la probabilidad máxima

---

## 📋 Resumen de archivos modificados

| Archivo | Cambios críticos | Cambios recomendados | Total cambios |
|---------|-----------------|---------------------|---------------|
| `rr-core.ttl` | 0 | 3 (punning + hasKey) | 3 |
| `rr-domain.ttl` | 2 (inScheme) | 0 | 2 |
| `rr-sentiment.ttl` | 0 | 1 (punning) | 1 |
| `rr-shapes.ttl` | 3 (ConceptScheme + props) | 4 (severity + pattern + constraint) | 7 |
| **TOTAL** | **5** | **8** | **13** |

---

## 🔍 Validación recomendada

### Comando pyshacl
```bash
pyshacl -s rr-shapes.ttl \
        -e rr-core.ttl \
        -e rr-domain.ttl \
        -e rr-sentiment.ttl \
        -d instances.ttl \
        -f human \
        -m
```

### Expectativas
- ✅ **0 violaciones críticas** (Violation)
- ⚠️ **Posibles warnings** de `rr:longitudTexto < 40` (ahora con severity Warning)
- ✅ **Validación de ConceptScheme** funcionando con IRI correcto
- ✅ **Detección de inconsistencias** etiqueta/probabilidades

---

## 📝 Notas técnicas

1. **URIs preservadas**: No se modificaron prefijos, namespaces ni IRIs existentes
2. **Etiquetas intactas**: Todos los `rdfs:label`, `skos:prefLabel` permanecen sin cambios
3. **Idiomas preservados**: Anotaciones en @es y @en mantenidas
4. **Formato conservado**: Espaciado, comentarios y estructura turtle respetados
5. **Comentarios agregados**: Cada archivo incluye bloque `# === CHANGE LOG ===` al final

---

## ⚠️ Advertencias

- Si pyshacl sigue reportando errores de ConceptScheme, verificar que todos los imports estén cargados
- El constraint de consistencia etiqueta/probabilidades puede generar falsos positivos si hay empates (ej: probPos = probNeu)
- La clave `owl:hasKey` requiere un reasoner OWL2 para ser efectiva (no es validada por SHACL)

---

## 🎯 Próximos pasos sugeridos

1. **Validar con pyshacl** usando el comando anterior
2. **Cargar en Protégé** y ejecutar reasoner (Pellet/HermiT)
3. **Generar informe de cobertura** de instancias vs shapes
4. **Documentar en tesis** los cambios realizados y su justificación
5. **Commit a git** con mensaje descriptivo del changelog

---

**Generado automáticamente** por GitHub Copilot  
**Revisión humana requerida** antes de deployment en producción
