# README ONTOLOGY— Reddit Research Ontology (RRO)

- **Autor**: Felipe Rosero
- Universidad San Francisco de Quito (USFQ)

## 0) Objetivo
### 0.1 del manual
Dejar documentado, de forma **ejecutable y reproducible**, cómo está construida y cómo se usa
la ontología RRO: módulos, insumos (artefactos), mapeos, restricciones **SHACL** y ejemplos de consulta.
Esto sirve tanto para tu tesis como para onboarding de colaboradores.

### 0.2 de la ontología
Estandarizar, organizar y enriquecer semánticamente la información de publicaciones de Reddit (en español e inglés, centradas en ciencia y tecnología) para usarle en el análisis del sentimiento de los autores los post en Reddit con respecto a la Inteligencia Artificial (IA).

---

## 1) Cargar la ontología en Protegé
1. Abrir la ontología en **Protégé 5.5+** y verifica que estén cargados los módulos:
   - `rr-core.ttl`, `rr-domain.ttl`, `rr-sentiment.ttl`, `rr-shapes.ttl`
2. Carga tus instancias `.ttl` (ver **Sección 5**) y ejecuta el *reasoner* + **SHACL**.
3. Ejecuta las consultas **SPARQL** (Sección 7) para responder preguntas básicas de prueba.



## 2) Componentes de la ontología (módulos)
- **`rr-core.ttl` (núcleo o base)**: clases/propiedades esenciales: `rr:Post`, `rr:Author`, `rr:Subreddit`,
  relaciones como `rr:publicadoPor` (↔ `rr:autorDe`), `rr:enSubreddit`, eje analítico mínimo
  (`rr:etiquetaSentimiento`, `rr:probPos/Neu/Neg`, `rr:tieneIntensidad`), vínculos a SKOS
  (`rr:trataSobre`, `rr:perteneceDominio`).
- **`rr-domain.ttl` (dominio)**: **SKOS ConceptScheme** del dominio (ciencia/tecnología) y conceptos
  concretos (p. ej., `rrdom:InteligenciaArtificial`) dentro de `rrdom:ContextoCienciaTecnologia`.
- **`rr-sentiment.ttl` (sentimiento)**: clases/individuos para **polaridad** (`rrsent:Positivo/Neutro/Negativo`),
  **emociones**, **modalidad** (`rrsent:Especulativa`, `rrsent:Cierta`, …), **objetivo del sentimiento**, temas éticos, etc.
- **`rr-shapes.ttl` (validación SHACL)**: reglas para asegurar integridad (idioma `es|en`,
  longitudes mínimas, **probabilidades [0,1] y suma≈1**, unicidad de ID, pertenencia de tópicos a un **ConceptScheme**,
  coherencia entre término de sentimiento y etiqueta, etc.).  
  > **Ajuste recomendado**: si el shape usa un placeholder para `skos:inScheme`, cámbialo a
  `rrdom:ContextoCienciaTecnologia` (tal como está en `rr-domain.ttl`).

---

## 3) Artefactos (Usados)

- **Prefijos / Namespaces**:  
  ontologia_rr_prefixes.csv

- **Propiedades de objeto** (dominio, rango, inversas, label):  
  ontologia_rr_obj_props.csv

- **Propiedades de datos** (dominio, rango, label):  
  ontologia_rr_data_props.csv

- **Clases** (núcleo + sentimiento):  
  ontologia_rr_classes.csv

- **Mapeo ETL — Excel ↔ TTL** (mantén sincronizado tu pipeline):  
  ontologia_rr_mapeo_excel_ttl.csv

---

## 4) Metodología (usada en la contrucción de la ontología)

**Paso 1 — Especificación planteada**  
Enfoque: enlazar datos Reddit (ES/EN) con semántica de dominio y capa de **sentimiento** para análisis posterior (ML/analytics).

**Paso 2 — Glosario y fuentes**  
Consolidar términos (Excel) y prefijos; reutilizar vocabularios: **SIOC** (foros/usuarios), **SKOS**, **PROV**, etc.

**Paso 3 — Conceptualización**  
Entidades: `Post`, `Author`, `Subreddit`, `Concept (SKOS)`; eje analítico: `Sentiment`, `Emocion`, `Modalidad`, `ObjetivoSentimiento`; relaciones: `publicadoPor`, `enSubreddit`, `etiquetaSentimiento`, `trataSobre`/`perteneceDominio`.

**Paso 4 — Formalización (OWL/Turtle)**  
Modular (core/domain/sentiment/shapes), con dominios/rangos, inversas, subclases, anotaciones.

**Paso 5 — Validación (SHACL)**  
- `rr:Post` debe tener `rr:identificador`, `rr:fechaCreacion (xsd:dateTime)`, `rr:idiomaDetectado ∈ {es,en}`,
  `rr:longitudTexto ≥ 40` (si se valida contenido textual), `rr:enSubreddit`, `rr:publicadoPor`.
- Si existen `rr:probPos/Neu/Neg` ⇒ cada una en `[0,1]` y **suma≈1**.
- Si hay `rr:tieneTerminoSentimiento` ⇒ debe existir `rr:etiquetaSentimiento` (Pos/Neu/Neg).
- Tópicos (`rr:trataSobre`/`rr:perteneceDominio`) deben ser `skos:Concept` dentro del `ConceptScheme` del dominio.

**Paso 6 — Instanciación (ETL/ingesta)**  
Mapea campos Reddit a TTL (ver CSV de mapeo), crea individuos de `rr:Author`, `rr:Subreddit`,
anota `rr:Post`, asigna tópicos SKOS cuando aplique, adjunta etiqueta/probabilidades de sentimiento si el modelo las provee.

**Paso 7 — Pruebas**  
Razonador (consistencia) y SHACL (0 violaciones).

---

## 5) Modelado de instancias (4 ejemplos del usuario)

### 5.1 Español — Ejemplo 1 (ID: 1n0xdsu)
```turtle
rr:post/1n0xdsu a rr:Post ;
  rdfs:label "que cafe recomiendan como regalo?"@es ;
  rr:identificador "1n0xdsu" ;
  rr:fechaCreacion "2025-09-26T20:25:43Z"^^xsd:dateTime ;
  rr:idiomaDetectado "es" ;
  rr:longitudTexto 166 ;
  rr:publicadoPor rr:author/Dangerous-Ad8184 ;
  rr:enSubreddit rr:subreddit/ecuador .
```

### 5.2 Español — Ejemplo 2 (ID: 1nfebin)
```turtle
rr:post/1nfebin a rr:Post ;
  rdfs:label "Cuándo se trata de usted? Cuando se tutea?"@es ;
  rr:identificador "1nfebin" ;
  rr:fechaCreacion "2025-10-12T03:44:29Z"^^xsd:dateTime ;
  rr:idiomaDetectado "es" ;
  rr:longitudTexto 708 ;
  rr:publicadoPor rr:author/thishful-winking ;
  rr:enSubreddit rr:subreddit/ecuador .
  ```
### 5.3 Inglés — Ejemplo 1 (ID: 1n32vio)
```turtle
rr:post/1n32vio a rr:Post ;
  rdfs:label "Thailand’s prime minister removed from office..."@en ;
  rr:identificador "1n32vio" ;
  rr:fechaCreacion "2025-09-29T08:36:41Z"^^xsd:dateTime ;
  rr:idiomaDetectado "en" ;
  rr:longitudTexto 0 ;
  rr:publicadoPor rr:author/perplexed-redditor ;
  rr:enSubreddit rr:subreddit/worldnews .
```

### 5.4 Inglés — Ejemplo 2 (ID: 1n01kjv)
```turtle
rr:post/1n01kjv a rr:Post ;
  rdfs:label "Ukraine Will Receive First Of Thousands..."@en ;
  rr:identificador "1n01kjv" ;
  rr:fechaCreacion "2025-09-24T18:24:01Z"^^xsd:dateTime ;
  rr:idiomaDetectado "en" ;
  rr:longitudTexto 0 ;
  rr:publicadoPor rr:author/NewSlinger ;
  rr:enSubreddit rr:subreddit/worldnews .
```

## 6) Validación SHACL (qué verifica y cómo “recorre” el grafo)
### 6.1 Qué valida
- **Target**: todos los rr:Post (sh:targetClass rr:Post).
- **Obligatorios**: rr:identificador, rr:fechaCreacion, rr:idiomaDetectado, rr:publicadoPor, rr:enSubreddit.
- **Valores**: idioma es|en; rr:longitudTexto ≥ 40; probPos/Neu/Neg ∈ [0,1], suma≈1.
- **Coherencias**: si rr:tieneTerminoSentimiento ⇒ debe haber rr:etiquetaSentimiento;
tópicos ⇒ skos:Concept dentro de rrdom:ContextoCienciaTecnologia.

### 6.2 Cómo recorre el grafo
```vbnet
rr:Post
  ├─ rr:publicadoPor ──► rr:Author
  ├─ rr:enSubreddit  ──► rr:Subreddit
  ├─ rr:etiquetaSentimiento ──► rrsent:Sentiment
  ├─ rr:trataSobre | rr:perteneceDominio ──► skos:Concept
  ├─ rr:probPos / rr:probNeu / rr:probNeg ──► xsd:decimal
  └─ rr:longitudTexto / rr:idiomaDetectado / rr:fechaCreacion ──► literales
```
# 6.3 Ejecución
- **En Protégé**: plugin SHACL → cargar rr-shapes.ttl → ejecutar.
- **En línea de comandos**:
```bash
pyshacl -s rr-shapes.ttl -d instances.ttl -f human -m
```
