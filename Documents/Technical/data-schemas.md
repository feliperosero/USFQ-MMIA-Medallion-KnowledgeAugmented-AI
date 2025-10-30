Zona Bronze
Descripción: Datos crudos obtenidos directamente de Reddit, organizados por subreddit y particionados en archivos .parquet.
Estructura:
bronze/
├── business/
├── Economics/
├── Health/
├── legacy/
├── politics/
├── raw_zst/
├── technews/
├── technology/
└── worldnews/

Campos:

Campo	Tipo de dato	Descripción	Ejemplo
id	string	Identificador único del post en Reddit	"t3_abc123"
titulo	string	Título del post	"Impacto de la IA en la economía"
texto	string	Contenido del post (si es texto)	"La inteligencia artificial está transformando..."
autor	string	Nombre de usuario del autor	"user123"
subreddit_nombre	string	Nombre del subreddit	"economics"
fecha_creacion	datetime	Fecha y hora de creación del post	"2025-08-31T10:00:00"
puntaje	integer	Puntuación del post	123
total_comentarios	integer	Número total de comentarios	45
url	string	URL del post	"https://reddit.com/r/economics/..."
Ejemplo de Registro:

{
  "id": "t3_abc123",
  "titulo": "Impacto de la IA en la economía",
  "texto": "La inteligencia artificial está transformando...",
  "autor": "user123",
  "subreddit_nombre": "economics",
  "fecha_creacion": "2025-08-31T10:00:00",
  "puntaje": 123,
  "total_comentarios": 45,
  "url": "https://reddit.com/r/economics/..."
}

Zona Silver
Descripción: Datos limpios y transformados, con deduplicación y enriquecimiento semántico.
Estructura:
silver/
└── silver.parquet

Campos:

Campo	Tipo de dato	Descripción	Ejemplo
id	string	Identificador único del post en Reddit	"t3_abc123"
titulo	string	Título del post	"Impacto de la IA en la economía"
texto	string	Contenido del post (si es texto)	"La inteligencia artificial está transformando..."
autor	string	Nombre de usuario del autor	"user123"
subreddit_nombre	string	Nombre del subreddit	"economics"
fecha_creacion	datetime	Fecha y hora de creación del post	"2025-08-31T10:00:00"
puntaje	integer	Puntuación del post	123
total_comentarios	integer	Número total de comentarios	45
url	string	URL del post	"https://reddit.com/r/economics/..."
is_adult	boolean	Indica si el post tiene contenido para adultos	false
is_spoiler	boolean	Indica si el post contiene spoilers	false
Ejemplo de Registro:
{
  "id": "t3_abc123",
  "titulo": "Impacto de la IA en la economía",
  "texto": "La inteligencia artificial está transformando...",
  "autor": "user123",
  "subreddit_nombre": "economics",
  "fecha_creacion": "2025-08-31T10:00:00",
  "puntaje": 123,
  "total_comentarios": 45,
  "url": "https://reddit.com/r/economics/...",
  "is_adult": false,
  "is_spoiler": false
}

Zona Gold
Descripción: Datos enriquecidos con ontología, reglas de inferencia y materialización en RDF.
Estructura:
gold/
├── rdf/
│   ├── ontology/
│   │   ├── reddit-ontology.ttl
│   │   ├── topic-scheme.ttl
│   │   └── swrl-rules.xml
│   ├── instances/
│   │   ├── posts/
│   │   ├── subreddits/
│   │   ├── authors/
│   │   └── domains/
│   └── materialized/
├── features/
│   ├── semantic-features.parquet
│   ├── text-features.parquet
│   └── graph-features.parquet
└── ml-ready/
    ├── training-data.parquet
    └── evaluation-data.parquet

Campos:

Campo	Tipo de dato	Descripción	Ejemplo
id	string	Identificador único del post en Reddit	"t3_abc123"
titulo	string	Título del post	"Impacto de la IA en la economía"
texto	string	Contenido del post (si es texto)	"La inteligencia artificial está transformando..."
autor	string	Nombre de usuario del autor	"user123"
subreddit_nombre	string	Nombre del subreddit	"economics"
fecha_creacion	datetime	Fecha y hora de creación del post	"2025-08-31T10:00:00"
has_topic	string	Tema asignado al post	"Economics"
has_post_type	string	Tipo de post asignado	"LinkPost"
engagement_score	float	Puntuación de interacción derivada	0.95
Ejemplo de Registro:

{
  "id": "t3_abc123",
  "titulo": "Impacto de la IA en la economía",
  "texto": "La inteligencia artificial está transformando...",
  "autor": "user123",
  "subreddit_nombre": "economics",
  "fecha_creacion": "2025-08-31T10:00:00",
  "has_topic": "Economics",
  "has_post_type": "LinkPost",
  "engagement_score": 0.95
}

Este diccionario de datos cubre todas las zonas del pipeline y asegura que los datos estén organizados, limpios y enriquecidos para su uso en modelos de machine learning y análisis semántico.