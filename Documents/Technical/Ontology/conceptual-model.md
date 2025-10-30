# Modelo Conceptual - Ontología Reddit (Actualizado)

## Resumen Ejecutivo

La ontología Reddit modela la estructura semántica de posts de Reddit con clasificación temática SKOS expandida, inferencia de tipos SWRL, y validación SHACL robusta.

**IRI Base**: `https://wfr.ai/onto/reddit#`
**Prefijo Unificado**: `rr:`

## Esquema de Temas SKOS (10 Conceptos)

### Conceptos Principales
1. **Technology** - Tecnología y programación
2. **Politics** - Temas políticos y gubernamentales  
3. **WorldNews** - Noticias y eventos mundiales
4. **Science** - Ciencia e investigación
5. **Health** - Salud y medicina
6. **Economics** - Temas económicos
7. **Business** - Negocios y empresas
8. **TechNews** - Noticias específicas de tecnología

### Conceptos Especializados (con skos:broader)
9. **MachineLearning** → broader: Technology
10. **ArtificialIntelligence** → broader: Technology

### Mapeo Subreddit → Tema
```
technology → Technology
technews → TechNews  
machinelearning → MachineLearning
artificialintelligence → ArtificialIntelligence
worldnews → WorldNews
science → Science
politics → Politics
business → Business
economics → Economics
health → Health
```

## Métricas de Calidad (Última Validación)

### OQuaRE
- **RROnto**: 0.1053 (10.53% densidad relaciones)
- **AROnto**: 0.1053 (densidad atributos)
- **INROnto**: 0.3333 (33.3% jerarquía materializada)

### Cobertura
- **Total Clases**: 19 (OWL + SKOS)
- **Propiedades Objeto**: 6
- **Propiedades Datos**: 2
- **Triples Total**: 15,362 (ontología + instancias)
- **Posts Procesados**: 1,099 (100% con tema y tipo)
- **Instancias Validadas**: 1,099 posts ✅

### Notas de Implementación
- **LinkPost**: Se materializa en Python; la regla SWRL queda como placeholder comentado
- **SKOS Integration**: ML/AI conceptos broader Technology exitosamente implementado
- **SPARQL Diagnostics**: Sin r/None, mapeo completo, extracción correcta

---

# Modelo conceptual — Vista Manchester (resumen)

Prefix: rr: <https://wfr.ai/onto/reddit#>
Prefix: sioc: <http://rdfs.org/sioc/ns#>
Prefix: schema: <https://schema.org/>
Prefix: skos: <http://www.w3.org/2004/02/skos/core#>
Prefix: prov: <http://www.w3.org/ns/prov#>
Prefix: time: <http://www.w3.org/2006/time#>
Prefix: dct: <http://purl.org/dc/terms/>

Class: rr:Post
  SubClassOf:
    sioc:Post,
    schema:SocialMediaPosting,
    (rr:hasSubreddit exactly 1 rr:Subreddit),
    (rr:hasAuthor some rr:Author),
    (prov:generatedAtTime some xsd:dateTime)

Class: rr:Subreddit
  SubClassOf: sioc:Forum

Class: rr:Author
  SubClassOf: sioc:UserAccount

Class: rr:Domain

Class: rr:Media
Class: rr:Image SubClassOf: rr:Media
Class: rr:Video SubClassOf: rr:Media
Class: rr:Gallery SubClassOf: rr:Media

Class: rr:PostType
  DisjointUnionOf: rr:TextPost, rr:LinkPost, rr:VideoPost, rr:GalleryPost, rr:MediaOnlyPost

Class: rr:Topic
  SubClassOf: skos:Concept

Class: rr:Quality
  DisjointUnionOf: rr:NewsItem, rr:Opinion

ObjectProperty: rr:hasSubreddit
  Domain: rr:Post
  Range: rr:Subreddit

ObjectProperty: rr:hasAuthor
  Domain: rr:Post
  Range: rr:Author

ObjectProperty: rr:linksToDomain
  Domain: rr:Post
  Range: rr:Domain

ObjectProperty: rr:hasMedia
  Domain: rr:Post
  Range: rr:Media

ObjectProperty: rr:hasPostType
  Domain: rr:Post
  Range: rr:PostType

ObjectProperty: rr:hasTopic
  Domain: rr:Post
  Range: rr:Topic

ObjectProperty: rr:hasQuality
  Domain: rr:Post
  Range: rr:Quality

DatatypeProperty: rr:redditId Range: xsd:string
DatatypeProperty: dct:title   Range: xsd:string
DatatypeProperty: schema:text Range: xsd:string
DatatypeProperty: schema:commentCount Range: xsd:integer
DatatypeProperty: rr:score Range: xsd:integer
DatatypeProperty: rr:upvoteRatio Range: xsd:decimal
DatatypeProperty: schema:url Range: xsd:anyURI
DatatypeProperty: prov:generatedAtTime Range: xsd:dateTime
DatatypeProperty: rr:isAdult Range: xsd:boolean
DatatypeProperty: rr:isSpoiler Range: xsd:boolean



Resumen tabular (para rápida lectura)
Elemento
Tipo
Dominio → Rango
Notas
rr:Post
Clase
—
Entidad principal (post Reddit)
rr:Subreddit
Clase
—
Contenedor (foro)
rr:Author
Clase
—
Cuenta de usuario
rr:Domain
Clase
—
Dominio externo (enlaces)
rr:Media (+ Image/Video/Gallery)
Clases
—
Activos multimedia
rr:PostType (+ Text/Link/Video/Gallery/MediaOnly)
Clases
—
Partición disjunta de tipos
rr:Topic
Clase (SKOS)
—
Esquema de temas
rr:Quality (+ NewsItem/Opinion)
Clases
—
Género periodístico
rr:hasSubreddit
Prop. objeto
Post → Subreddit
Cardinalidad = 1
rr:hasAuthor
Prop. objeto
Post → Author
≥1
rr:linksToDomain
Prop. objeto
Post → Domain
0..*
rr:hasMedia
Prop. objeto
Post → Media
0..*
rr:hasPostType
Prop. objeto
Post → PostType
0..1 (materializado)
rr:hasTopic
Prop. objeto
Post → Topic
0..* (reglas)
rr:hasQuality
Prop. objeto
Post → Quality
0..1 (reglas)
rr:redditId
Prop. dato
Post → xsd:string
Obligatorio
dct:title
Prop. dato
Post → xsd:string
ES @es
schema:text
Prop. dato
Post → xsd:string
Opcional
schema:commentCount
Prop. dato
Post → xsd:integer
—
rr:score
Prop. dato
Post → xsd:integer
—
rr:upvoteRatio
Prop. dato
Post → xsd:decimal
—
schema:url
Prop. dato
Post → xsd:anyURI
—
prov:generatedAtTime
Prop. dato
Post → xsd:dateTime
—
rr:isAdult / rr:isSpoiler
Prop. dato
Post → xsd:boolean
—
