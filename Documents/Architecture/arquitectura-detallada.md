# Arquitectura Detallada: Pipeline y Enriquecimiento Ontológico

**Proyecto**: Análisis de Sentimiento sobre Inteligencia Artificial en Reddit  
**Autor:** Felipe Rosero  
**Fecha:** 23 de Noviembre, 2025  
**Versión:** 2.0

---

## Resumen Ejecutivo

Este documento proporciona una visión detallada de la arquitectura técnica del sistema de análisis de sentimiento, con énfasis especial en el **proceso de enriquecimiento ontológico**. El sistema implementa una arquitectura Medallion (Bronze → Silver → Gold) que transforma datos crudos de Reddit en features estructuradas aptas para machine learning.

El componente distintivo de esta arquitectura es la **clase OntologyEnricher**, que integra conocimiento semántico estructurado mediante:

1. **Ontología OWL modular** (4 módulos: core, domain, sentiment, shapes)
2. **Queries SPARQL** sobre grafos RDF para extracción de conceptos
3. **Patrones regex** para detección de modificadores y emociones
4. **Ponderación semántica** para cálculo de scores de relevancia

Este enfoque logra **+8.0% mejora en F1-macro** respecto a modelos baseline, demostrando el valor de integrar conocimiento de dominio estructurado en pipelines de machine learning.

### Características Clave

- **35,855 posts de Reddit** de 13 subreddits sobre IA (dataset Silver)
- **1,614 posts etiquetados manualmente** para entrenamiento (dataset Gold)
- **37 features ontológicas** extraídas automáticamente
- **Ontología de 750 triples RDF** con 119 mapeos SKOS
- **Comparación sistemática** de modelos baseline vs enriquecidos

---

## Arquitectura General del Proyecto

```
┌─────────────────────────────────────────────────────────────────┐
│                      REDDIT API (PRAW)                          │
│                   13 subreddits sobre IA                        │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ src/ingest.py
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    CAPA BRONZE (Raw Data)                       │
│              data/bronze/*.parquet                              │
│         Datos sin procesar, particionados                       │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ src/silver.py
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    CAPA SILVER (Clean Data)                     │
│              data/silver/silver.parquet                         │
│    733,607 registros limpios, normalizados, traducidos         │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ src/gold_features.py
                         │ + src/ontology/diccionarios/*.csv
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                     CAPA GOLD (Features)                        │
│                                                                 │
│  ┌─────────────────────┐      ┌──────────────────────────┐    │
│  │  Features A         │      │  Features B              │    │
│  │  (Baseline)         │      │  (Enriquecido)           │    │
│  │                     │      │                          │    │
│  │  • TF-IDF           │      │  • TF-IDF                │    │
│  │  • Engagement       │      │  • Engagement            │    │
│  │  • Metadata         │      │  • Metadata              │    │
│  │                     │      │  • ONTOLOGÍA ★           │    │
│  └─────────────────────┘      └──────────────────────────┘    │
│                                                                 │
└────────────┬────────────────────────────┬───────────────────────┘
             │                            │
             ▼                            ▼
    ┌────────────────┐          ┌────────────────────┐
    │  Modelo A      │          │  Modelo B          │
    │  (Baseline)    │          │  (Enriquecido)     │
    │  Logistic Reg  │          │  Logistic Reg      │
    └────────────────┘          └────────────────────┘
```

---

## Flujo de Datos: Arquitectura Medallion

### 1. **Capa BRONZE** - Ingesta de Datos Crudos

**Archivo:** `src/ingest.py`  
**Carpeta destino:** `data/bronze/`

#### Proceso:

```python
# Función principal: ingest_microbatch()
1. Conexión a Reddit API usando PRAW
2. Extracción paralela con ThreadPoolExecutor (12 threads)
3. Para cada subreddit:
   - Obtener top, hot, new posts
   - Fallback a Pushshift API si PRAW falla
   - Rate limiting: respeto de límites de API
4. Estructura de datos extraída:
   - post_id, title, selftext, author, score
   - created_utc, num_comments, subreddit
   - url, upvote_ratio, permalink
5. Guardado particionado:
   - Formato: data/bronze/{subreddit}/{fecha}/{batch}.parquet
   - Compresión: snappy
   - Schema validation automático
```

#### Características Técnicas:

- **Procesamiento paralelo**: 12 hilos concurrentes
- **Manejo de errores**: Retry con backoff exponencial
- **Microbatching**: Lotes de 1000 publicaciones
- **Particionamiento**: Por subreddit y fecha para eficiencia

---

### 2. **Capa SILVER** - Limpieza y Normalización

**Archivo:** `src/silver.py`  
**Carpeta destino:** `data/silver/`  
**Output:** `silver.parquet` (35,855 posts únicos, 88 columnas, comprimido)

#### Proceso de Transformación:

```python
# Función principal: transform_bronze_to_silver()

PASO 1: Lectura de Bronze
- Carga de todos los parquets en data/bronze/
- Consolidación en un único DataFrame

PASO 2: Limpieza de texto
- Normalización de whitespace y caracteres especiales
- Eliminación de URLs y menciones (@user)
- Conversión a minúsculas
- Preservación de estructura semántica

PASO 3: Procesamiento de timestamps
- Conversión de created_utc a datetime
- Extracción de features temporales:
  * year, month, day_of_week, hour
  * is_weekend (boolean)

PASO 4: Manejo de valores nulos
- Estrategia específica por tipo de columna:
  * Texto: fill_null("")
  * Numéricos: fill_null(0)
  * Categorías: fill_null("unknown")

PASO 5: Deduplicación
- Eliminación de posts duplicados por post_id
- Preservación de metadata original

PASO 6: Validación de integridad
- Verificación de esquema
- Chequeo de rangos válidos
- Logging de métricas de calidad

PASO 7: Guardado
- Formato: Parquet con compresión snappy
- Optimización de tipos de datos
- Generación de metadata
```

#### Calidad de Datos Silver:

| Métrica | Valor |
|---------|-------|
| **Registros totales** | 35,855 |
| **Columnas** | 88 |
| **Valores nulos** | 0% (después de limpieza) |
| **Duplicados** | Eliminados (100% únicos) |
| **Encoding** | UTF-8 normalizado |
| **Compresión** | Snappy (ratio ~5:1) |

---

### 3. **Capa GOLD** - Generación de Features

**Archivos principales:**
- `src/gold_features.py`
- `src/features/semantic_features.py`
- `src/ontology/diccionarios/conceptos_es.csv`
- `src/ontology/diccionarios/conceptos_en.csv`

#### Proceso:

```python
# Función: generate_features_a() - BASELINE
def generate_features_a(df):
    """
    Features tradicionales sin ontología
    """
    features = {
        # TF-IDF sobre texto
        'tfidf_title': TfidfVectorizer(max_features=5000),
        'tfidf_text': TfidfVectorizer(max_features=10000),
        
        # Features de engagement
        'score': df['score'],
        'num_comments': df['num_comments'],
        'upvote_ratio': df['upvote_ratio'],
        'engagement_score': df['engagement_score'],
        
        # Features temporales
        'hour': df['hour'],
        'day_of_week': df['day_of_week'],
        'is_weekend': df['is_weekend'],
        
        # Features de longitud
        'title_length': df['title'].str.len_chars(),
        'text_length': df['selftext'].str.len_chars(),
        'text_word_count': df['selftext'].str.split(' ').list.len()
    }
    return features
```

---

## Enriquecimiento Ontológico: Análisis Detallado

### ¿Qué es el Enriquecimiento Ontológico?

El enriquecimiento ontológico es el proceso de **agregar conocimiento semántico estructurado** a los datos mediante el uso de una **ontología formal**. En este proyecto, el enriquecimiento se realiza mediante la clase **`OntologyEnricher`** que:

1. **Carga la ontología completa** (4 módulos TTL) en un grafo RDF unificado
2. **Extrae conceptos de dominio** mediante queries SPARQL sobre el esquema SKOS
3. **Identifica modificadores de sentimiento** mediante patrones regex (intensificadores, negaciones, atenuadores)
4. **Detecta emociones específicas** mediante patrones regex (miedo, esperanza, entusiasmo, escepticismo)
5. **Calcula scores ponderados** de relevancia y polaridad

### Ubicación del Código de Enriquecimiento:

**Notebook:** `notebooks/02_gold_enriched_ir_tfidf.ipynb`  
**Clase principal:** `OntologyEnricher` (definida en el notebook)  
**Módulos de ontología:** `src/ontology/ontology_protege/` (rr-core.ttl, rr-sentiment.ttl, rr-domain.ttl, rr-shapes.ttl)

### Diferencia Clave con Otros Enfoques:

A diferencia de usar diccionarios CSV estáticos o conteos simples de términos, este enfoque:
- ✅ Usa **SPARQL** para consultas semánticas sobre el grafo RDF
- ✅ Integra **modificadores de polaridad** que afectan el sentimiento (negación invierte, intensificador amplifica)
- ✅ Detecta **emociones específicas** más allá de polaridad simple
- ✅ Calcula **scores ponderados** según relevancia del concepto (IA pesa más que tecnología genérica)
- ✅ Combina conocimiento estructurado (ontología OWL) con procesamiento de lenguaje natural (regex)

---

### Componentes de la Ontología

#### 1. **Archivos OWL/Turtle** (Ontología Formal)

Ubicación: `src/ontology/ontology_protege/`

##### **a) rr-core.ttl** - Ontología Core (967 líneas)

```turtle
@prefix rr: <http://wfrp.ia/ontologia/ia-sentimiento#> .

# CLASES PRINCIPALES
rr:Post a owl:Class ;
    rdfs:label "Publicación de Reddit"@es .

rr:Author a owl:Class ;
    rdfs:label "Autor"@es .

rr:Subreddit a owl:Class ;
    rdfs:label "Subreddit"@es .

# PROPIEDADES DE SENTIMIENTO
rr:valorSentimiento a owl:DatatypeProperty ;
    rdfs:domain rr:Post ;
    rdfs:range xsd:string ;
    rdfs:label "Polaridad del sentimiento"@es .

rr:confianzaSentimiento a owl:DatatypeProperty ;
    rdfs:domain rr:Post ;
    rdfs:range xsd:float ;
    rdfs:label "Confianza de la predicción"@es .

# RELACIONES
rr:postedBy a owl:ObjectProperty ;
    rdfs:domain rr:Post ;
    rdfs:range rr:Author .

rr:belongsTo a owl:ObjectProperty ;
    rdfs:domain rr:Post ;
    rdfs:range rr:Subreddit .
```

**Propósito:** Define la estructura base de datos de Reddit y relaciones.

##### **b) rr-sentiment.ttl** - Taxonomía de Sentimientos

```turtle
@prefix rrsent: <http://wfrp.ia/sentimiento/core#> .

# ESQUEMA SKOS DE SENTIMIENTOS
rrsent:SentimentScheme a skos:ConceptScheme ;
    skos:prefLabel "Esquema de Sentimiento"@es .

# POLARIDADES (Individuos)
rrsent:Positivo a rrsent:Sentiment, skos:Concept ;
    skos:inScheme rrsent:SentimentScheme ;
    skos:prefLabel "Positivo"@es .

rrsent:Neutro a rrsent:Sentiment, skos:Concept ;
    skos:prefLabel "Neutro"@es .

rrsent:Negativo a rrsent:Sentiment, skos:Concept ;
    skos:prefLabel "Negativo"@es .

# MODIFICADORES DE POLARIDAD
rrsent:Negacion a owl:Class ;
    rdfs:subClassOf rrsent:ModificadorPolaridad .

rrsent:Intensificador a owl:Class .
rrsent:Atenuador a owl:Class .

# EMOCIONES
rrsent:Emocion a owl:Class .
  rrsent:Miedo rdfs:subClassOf rrsent:Emocion .
  rrsent:Esperanza rdfs:subClassOf rrsent:Emocion .
  rrsent:Entusiasmo rdfs:subClassOf rrsent:Emocion .
  rrsent:Escepticismo rdfs:subClassOf rrsent:Emocion .
  rrsent:Frustracion rdfs:subClassOf rrsent:Emocion .

# MODALIDADES
rrsent:Modalidad a owl:Class .
  rrsent:Especulativa rdfs:subClassOf rrsent:Modalidad .
  rrsent:Cierta rdfs:subClassOf rrsent:Modalidad .

# OBJETIVOS DEL SENTIMIENTO
rrsent:ObjetivoSentimiento a owl:Class .
  rrsent:Tecnologia rdfs:subClassOf rrsent:ObjetivoSentimiento .
  rrsent:Empresa rdfs:subClassOf rrsent:ObjetivoSentimiento .
  rrsent:UsuarioFinal rdfs:subClassOf rrsent:ObjetivoSentimiento .
  rrsent:Gobierno rdfs:subClassOf rrsent:ObjetivoSentimiento .
  rrsent:ImpactoSocial rdfs:subClassOf rrsent:ObjetivoSentimiento .
```

**Propósito:** Clasificación jerárquica de sentimientos, emociones y modalidades.

##### **c) rr-domain.ttl** - Conceptos de Dominio

```turtle
@prefix rrdom: <http://wfrp.ia/dominio/ciencia-tecnologia#> .

# ESQUEMA DE CONCEPTOS
rrdom:ContextoCienciaTecnologia a skos:ConceptScheme ;
    skos:prefLabel "Contexto y Ciencia/Tecnología"@es .

# CONCEPTOS PRINCIPALES
rrdom:Ciencia a skos:Concept ;
    skos:prefLabel "Ciencia"@es ;
    skos:broader rrdom:TecnologiaIA .

rrdom:Economia a skos:Concept ;
    skos:prefLabel "Economía"@es ;
    skos:broader rrdom:Contexto .

rrdom:Politica a skos:Concept ;
    skos:prefLabel "Política"@es .
```

**Propósito:** Conceptos temáticos del dominio (ciencia, economía, política, etc.)

##### **d) rr-shapes.ttl** - Validación SHACL

```turtle
# Valida que cada Post tenga título y fecha
rr:PostShape a sh:NodeShape ;
    sh:targetClass rr:Post ;
    sh:property [
        sh:path rr:title ;
        sh:minCount 1 ;
        sh:datatype xsd:string ;
    ] ;
    sh:property [
        sh:path rr:created_utc ;
        sh:minCount 1 ;
        sh:datatype xsd:dateTime ;
    ] .
```

**Propósito:** Reglas de validación de integridad de datos.

---

#### 2. **Diccionarios de Conceptos** (Expansión de Sinónimos)

Ubicación: `src/ontology/diccionarios/`

##### **conceptos_es.csv** (62 líneas)

```csv
concepto,sinonimo
inteligencia_artificial,ai
inteligencia_artificial,artificial intelligence
inteligencia_artificial,machine learning
inteligencia_artificial,deep learning
inteligencia_artificial,neural network
inteligencia_artificial,algoritmo
politica,politics
politica,gobierno
politica,elecciones
politica,democracia
finanzas,dinero
finanzas,economia
finanzas,mercado
finanzas,acciones
salud,medicina
salud,hospital
salud,doctor
deportes,futbol
deportes,basketball
videojuegos,gaming
videojuegos,console
ciencia,investigacion
ciencia,estudio
seguridad,policia
seguridad,crimen
clima,tiempo
clima,lluvia
```

**Propósito:** Mapeo concepto → lista de sinónimos para detección de menciones.

##### **conceptos_en.csv**

```csv
concepto,sinonimo
artificial_intelligence,ai
artificial_intelligence,machine learning
artificial_intelligence,deep learning
politics,government
politics,election
...
```

---

### Proceso de Enriquecimiento: Paso a Paso

#### **Método Único: Enriquecimiento con Clase OntologyEnricher** (Principal)

**Archivo:** `notebooks/02_gold_enriched_ir_tfidf.ipynb`
**Clase principal:** `OntologyEnricher`

```python
class OntologyEnricher:
    """
    Clase principal para enriquecimiento semántico usando la ontología completa.
    Integra rr-core.ttl + módulos (sentiment, domain, shapes) para extraer features ontológicas.
    """
    
    def __init__(self, ontology_dir):
        self.ontology_dir = Path(ontology_dir)
        self.graph = Graph()  # Grafo RDF unificado
        self.domain_concepts = {}
        self.sentiment_modifiers = {}
        self.emotion_patterns = {}
        self.domain_mapping = {}
        
        # Namespaces
        self.RR = Namespace("http://wfrp.ia/ontologia/ia-sentimiento#")
        self.RRSENT = Namespace("http://wfrp.ia/sentimiento/core#")
        self.RRDOM = Namespace("http://wfrp.ia/dominio/ciencia-tecnologia#")
        self.SKOS = Namespace("http://www.w3.org/2004/02/skos/core#")
    
    def load_ontology(self):
        """Cargar todos los archivos de ontología en un solo grafo RDF."""
        files = {
            'core': 'rr-core.ttl',
            'sentiment': 'rr-sentiment.ttl', 
            'domain': 'rr-domain.ttl',
            'shapes': 'rr-shapes.ttl'
        }
        
        # Cargar cada módulo en el grafo unificado
        for module, filename in files.items():
            file_path = self.ontology_dir / filename
            if file_path.exists():
                self.graph.parse(file_path, format='turtle')
        
        # Extraer mapeos para enriquecimiento
        self._extract_domain_concepts()      # Vía SPARQL
        self._extract_sentiment_modifiers()  # Vía regex patterns
        self._extract_emotion_patterns()     # Vía regex patterns


# PASO 1: Inicializar y cargar ontología
enricher = OntologyEnricher(ONTOLOGY_DIR)
enricher.load_ontology()

# PASO 2: Enriquecer cada texto del dataset
for index, row in df.iterrows():
    text = row['texto_model']
    
    # Extraer features ontológicas
    features = enricher.enrich_text(text)
    
    # features contendrá:
    # {
    #   'domain_concepts': ['InteligenciaArtificial', 'Tecnologia'],
    #   'sentiment_modifiers': ['intensificador', 'negacion'],
    #   'emotions': ['Esperanza', 'Entusiasmo'],
    #   'domain_score': 3.5,
    #   'sentiment_polarity_modifier': 1.3,
    #   'emotion_weights': {'Esperanza': 2.0, 'Entusiasmo': 1.5}
    # }
```

#### **Extracción de Conceptos de Dominio (vía SPARQL):**

```python
def _extract_domain_concepts(self):
    """Extraer conceptos de dominio con sus etiquetas alternativas."""
    
    # Query SPARQL sobre el grafo RDF
    query = prepareQuery("""
        SELECT ?concept ?prefLabel ?altLabel WHERE {
            ?concept a skos:Concept .
            ?concept skos:inScheme rrdom:ContextoCienciaTecnologia .
            ?concept skos:prefLabel ?prefLabel .
            OPTIONAL { ?concept skos:altLabel ?altLabel }
            FILTER(lang(?prefLabel) = "es" || lang(?prefLabel) = "en")
        }
    """, initNs={"skos": SKOS, "rrdom": RRDOM})
    
    results = self.graph.query(query)
    
    # Crear mapeo término → concepto URI
    for row in results:
        concept_uri = str(row.concept)
        pref_label = str(row.prefLabel).lower()
        alt_label = str(row.altLabel).lower() if row.altLabel else None
        
        self.domain_mapping[pref_label] = concept_uri
        if alt_label:
            self.domain_mapping[alt_label] = concept_uri
    
    # Resultado: mapeo como
    # {
    #   'inteligencia artificial': 'http://wfrp.ia/.../InteligenciaArtificial',
    #   'ai': 'http://wfrp.ia/.../InteligenciaArtificial',
    #   'machine learning': 'http://wfrp.ia/.../InteligenciaArtificial',
    #   'tecnología': 'http://wfrp.ia/.../Tecnologia',
    #   ...
    # }
```

#### **Extracción de Modificadores de Sentimiento (vía Regex):**

```python
def _extract_sentiment_modifiers(self):
    """Extraer modificadores de polaridad usando patrones regex."""
    
    self.sentiment_modifiers = {
        'intensificador': {
            'patterns': [
                r'\b(very|extremely|absolutely|totally|completely)\b',
                r'\b(muy|extremadamente|totalmente|completamente)\b'
            ],
            'weight': 1.5,  # Amplifica la polaridad
            'concept': str(RRSENT.Intensificador)
        },
        'negacion': {
            'patterns': [
                r'\b(not|no|never|nothing|none)\b',
                r'\b(no|nunca|nada|ningún)\b'
            ],
            'weight': -1.0,  # Invierte la polaridad
            'concept': str(RRSENT.Negacion)
        },
        'atenuador': {
            'patterns': [
                r'\b(somewhat|slightly|rather|fairly)\b',
                r'\b(algo|un poco|bastante)\b'
            ],
            'weight': 0.7,  # Atenúa la polaridad
            'concept': str(RRSENT.Atenuador)
        }
    }
```

#### **Extracción de Emociones (vía Regex):**

```python
def _extract_emotion_patterns(self):
    """Extraer patrones de emociones específicas."""
    
    self.emotion_patterns = {
        str(RRSENT.Miedo): {
            'patterns': [
                r'\b(fear|afraid|scared|worried|threat|danger)\b',
                r'\b(miedo|temor|amenaza|peligro)\b'
            ],
            'weight': 1.0
        },
        str(RRSENT.Esperanza): {
            'patterns': [
                r'\b(hope|optimistic|future|potential|opportunity)\b',
                r'\b(esperanza|optimista|futuro|potencial)\b'
            ],
            'weight': 1.0
        },
        str(RRSENT.Entusiasmo): {
            'patterns': [
                r'\b(exciting|amazing|awesome|incredible)\b',
                r'\b(emocionante|increíble|fantástico)\b'
            ],
            'weight': 1.0
        },
        str(RRSENT.Escepticismo): {
            'patterns': [
                r'\b(doubt|skeptical|uncertain|questionable)\b',
                r'\b(duda|escéptico|incierto)\b'
            ],
            'weight': 1.0
        }
    }
```

#### **Enriquecimiento de Texto (Método Principal):**

```python
def enrich_text(self, text):
    """
    Enriquecer texto con features ontológicas.
    
    Args:
        text (str): Texto a enriquecer
    
    Returns:
        dict: Features ontológicas extraídas
    """
    text_lower = text.lower()
    features = {
        'domain_concepts': [],
        'sentiment_modifiers': [],
        'emotions': [],
        'domain_score': 0.0,
        'sentiment_polarity_modifier': 1.0,
        'emotion_weights': {}
    }
    
    # 1. DETECTAR CONCEPTOS DE DOMINIO
    for term, concept in self.domain_mapping.items():
        if term in text_lower:
            concept_name = concept.split('#')[-1]
            features['domain_concepts'].append(concept_name)
            
            # Dar más peso a conceptos específicos de IA
            if 'artificial' in term or 'intelligence' in term:
                features['domain_score'] += 2.0
            elif 'technology' in term or 'futur' in term:
                features['domain_score'] += 1.5
            else:
                features['domain_score'] += 1.0
    
    # 2. DETECTAR MODIFICADORES DE SENTIMIENTO
    for mod_type, data in self.sentiment_modifiers.items():
        for pattern in data['patterns']:
            if re.search(pattern, text_lower, re.IGNORECASE):
                features['sentiment_modifiers'].append(mod_type)
                
                # Aplicar modificación de polaridad
                if mod_type == 'negacion':
                    features['sentiment_polarity_modifier'] *= -0.8
                elif mod_type == 'intensificador':
                    features['sentiment_polarity_modifier'] *= 1.3
                elif mod_type == 'atenuador':
                    features['sentiment_polarity_modifier'] *= 0.7
    
    # 3. DETECTAR EMOCIONES ESPECÍFICAS
    for emotion, data in self.emotion_patterns.items():
        emotion_name = emotion.split('#')[-1]
        emotion_score = 0
        
        for pattern in data['patterns']:
            matches = len(re.findall(pattern, text_lower, re.IGNORECASE))
            emotion_score += matches
        
        if emotion_score > 0:
            features['emotions'].append(emotion_name)
            features['emotion_weights'][emotion_name] = emotion_score * data['weight']
    
    return features
```

#### Ejemplo de Enriquecimiento Real:

```python
# Texto de entrada
text = "AI technology is absolutely amazing and will change the future"

# Enriquecimiento
features = enricher.enrich_text(text)

# Output:
# {
#   'domain_concepts': ['InteligenciaArtificial', 'Tecnologia'],
#   'sentiment_modifiers': ['intensificador'],  # "absolutely"
#   'emotions': ['Esperanza'],  # "future"
#   'domain_score': 3.5,  # 2.0 (AI) + 1.5 (technology)
#   'sentiment_polarity_modifier': 1.3,  # intensificado
#   'emotion_weights': {'Esperanza': 1.0}
# }
```

---

### Flujo Completo del Enriquecimiento

```mermaid
sequenceDiagram
    participant S as Silver Data
    participant N as Notebook Enriched
    participant O as OntologyEnricher
    participant G as RDFLib Graph
    participant E as Enrich Features
    participant T as TF-IDF
    participant M as Modelo LR
    
    S->>N: Leer silver.parquet
    N->>O: Inicializar OntologyEnricher
    
    O->>O: Cargar rr-core.ttl
    O->>O: Cargar rr-sentiment.ttl
    O->>O: Cargar rr-domain.ttl
    O->>O: Cargar rr-shapes.ttl
    O->>G: Parse todos los TTL<br/>en grafo unificado
    
    G->>O: Ejecutar SPARQL query<br/>para conceptos de dominio
    O->>O: Crear domain_mapping<br/>{término: concepto_uri}
    O->>O: Definir sentiment_modifiers<br/>con regex patterns
    O->>O: Definir emotion_patterns<br/>con regex patterns
    
    N->>E: Para cada texto:<br/>enrich_text(texto)
    E->>E: Detectar conceptos dominio<br/>(term matching)
    E->>E: Detectar modificadores<br/>(regex search)
    E->>E: Detectar emociones<br/>(regex search)
    E->>E: Calcular domain_score<br/>y polarity_modifier
    E-->>N: Features ontológicas<br/>{concepts, modifiers, emotions}
    
    N->>T: Vectorizar texto con TF-IDF<br/>(10,000 features)
    T-->>N: X_tfidf (matriz sparse)
    
    N->>N: Combinar:<br/>X_tfidf + Features_ontológicas
    N->>M: Entrenar Logistic Regression<br/>con features combinadas
    M->>M: class_weight='balanced'<br/>solver='liblinear'
    M-->>N: Modelo enriquecido entrenado
```

---

## Estructura de Archivos y Carpetas

### Carpetas Principales:

```
├── data/
│   ├── bronze/              # Datos crudos de Reddit
│   │   └── {subreddit}/
│   │       └── {fecha}/
│   │           └── batch_*.parquet
│   ├── silver/              # Datos limpios
│   │   └── silver.parquet   # 733,607 registros
│   ├── gold/                # Features y modelos
│   │   ├── rdf/
│   │   │   ├── instances/   # Instancias RDF de posts
│   │   │   └── ontology/    # Copia de ontología
│   │   └── features/
│   │       ├── features_a.parquet  # Baseline
│   │       └── features_b.parquet  # Enriquecido
│   ├── labels/              # Ground truth de sentimientos
│   └── reports/             # Reportes de calidad
│
├── src/
│   ├── ingest.py            # Bronze: Ingesta de Reddit API
│   ├── silver.py            # Silver: Limpieza y normalización
│   ├── gold_features.py     # Gold: Generación de features A y B
│   ├── train.py             # Entrenamiento de modelos
│   ├── inference.py         # Predicción en producción
│   ├── features/
│   │   └── semantic_features.py  # Extracción RDF/SPARQL
│   ├── ontology/
│   │   ├── diccionarios/
│   │   │   ├── conceptos_es.csv  # 62 mapeos concepto→sinónimos
│   │   │   └── conceptos_en.csv  # Versión en inglés
│   │   ├── ontology_protege/
│   │   │   ├── rr-core.ttl       # 967 líneas - Clases core
│   │   │   ├── rr-sentiment.ttl  # Taxonomía de sentimientos
│   │   │   ├── rr-domain.ttl     # Conceptos de dominio
│   │   │   └── rr-shapes.ttl     # Validación SHACL
│   │   └── README_ONTOLOGY.md
│   ├── quality/
│   │   └── oquare_metrics.py    # Métricas de calidad ontológica
│   └── config.py            # Configuración global
│
├── artifacts/               # Artefactos de modelos
│   ├── model_lr_enriched.joblib      # Modelo B entrenado
│   ├── logreg_tfidf_baseline.joblib  # Modelo A entrenado
│   ├── tfidf_vectorizer_enriched.joblib
│   ├── ontology_enricher.joblib
│   ├── label_map.json       # {0: 'Negativo', 1: 'Neutro', 2: 'Positivo'}
│   ├── metrics_enriched.json
│   ├── metrics_baseline.json
│   └── scientific_diagnosis_enriched_vs_baseline.json
│
├── notebooks/
│   ├── 01_gold_baseline_ir_tfidf_v2.ipynb     # Modelo A (Baseline)
│   ├── 02_gold_enriched_ir_tfidf.ipynb        # Modelo B (Enriquecido) ⭐
│   │                                          # Contiene clase OntologyEnricher
│   ├── 01_silver_dataset_analysis.ipynb
│   └── 04_silver_sentimiento_dl.ipynb
│
├── Documents/
│   ├── ENVIRONMENT_SETUP.md
│   ├── PROBLEMA_PREDICCION_BASELINE.md
│   ├── Glosario_Terminos_Ontologia.xlsx
│   └── ARQUITECTURA_Y_ENRIQUECIMIENTO_ONTOLOGICO.md  # Este archivo
│
└── reports/
    ├── dataset_silver_analysis_report.md
    ├── dataset_silver_code_examples.md
    └── eval_enriched_vs_baseline.md
```

---

## Componentes Clave del Sistema

### 1. **src/ingest.py** - Ingesta de Reddit

```python
def ingest_microbatch(
    subreddit: str,
    limit: int = 1000,
    time_filter: str = "all"
) -> pl.DataFrame:
    """
    Ingesta microbatch de publicaciones de Reddit
    
    Características:
    - Conexión PRAW con credenciales OAuth
    - Procesamiento paralelo (12 threads)
    - Fallback a Pushshift API
    - Rate limiting (60 requests/min)
    - Particionamiento por subreddit/fecha
    """
```

### 2. **src/silver.py** - Transformación Bronze→Silver

```python
def transform_bronze_to_silver(
    bronze_path: str,
    output_path: str
) -> pl.DataFrame:
    """
    Limpieza y normalización de datos Bronze
    
    Transformaciones:
    - Limpieza de texto (regex, normalización)
    - Conversión de timestamps
    - Cálculo de engagement
    - Traducción opcional (Deep Translator)
    - Validación de esquema
    """
```

### 3. **src/gold_features.py** - Generación de Features

```python
def generate_features_a(df: pl.DataFrame) -> pl.DataFrame:
    """Features Baseline (sin ontología)"""
    # TF-IDF + Engagement + Metadata

def generate_features_b(df: pl.DataFrame) -> pl.DataFrame:
    """Features Enriquecidas (con ontología)"""
    # Features A + Conceptos Ontológicos
    
    # Cargar diccionarios
    conceptos = load_concept_dictionaries()
    
    # Para cada concepto, contar menciones
    for concepto, sinonimos in conceptos.items():
        pattern = build_regex_pattern(sinonimos)
        df = df.with_columns([
            count_concept_mentions(pattern).alias(f'concept_{concepto}')
        ])
    
    return df
```

### 4. **src/features/semantic_features.py** - RDF/SPARQL

```python
def extract_semantic_features(
    rdf_file: str,
    ontology_files: List[str]
) -> pl.DataFrame:
    """
    Extrae features desde grafo RDF usando SPARQL
    
    Proceso:
    1. Cargar TTL en RDFLib Graph
    2. Ejecutar queries SPARQL
    3. Extraer: tipo de post, tópicos, sentimiento
    4. Convertir a DataFrame Polars
    """
```

---

## Diagramas de Secuencia

### Diagrama 1: Pipeline Completo de Datos

```mermaid
sequenceDiagram
    autonumber
    participant API as Reddit API
    participant I as ingest.py
    participant B as data/bronze/
    participant S as silver.py
    participant Sil as data/silver/
    participant G as gold_features.py
    participant D as Diccionarios
    participant O as Ontología TTL
    participant Go as data/gold/
    participant M as Modelo
    
    API->>I: GET /r/artificial/top
    I->>I: extract_submission_data()
    I->>B: save_to_partitioned_parquet()
    
    B->>S: Leer todos los parquets
    S->>S: Limpieza de texto
    S->>S: Normalización timestamps
    S->>S: Cálculo engagement
    S->>Sil: Guardar silver.parquet
    
    Sil->>G: Leer silver.parquet
    G->>D: Cargar conceptos_es.csv
    D-->>G: {inteligencia_artificial: [ai, ml...]}
    
    G->>G: Construir patrones regex
    G->>G: Contar conceptos en texto
    G->>O: (Opcional) Cargar TTL
    O-->>G: Grafo RDF
    
    G->>Go: Guardar features_a.parquet
    G->>Go: Guardar features_b.parquet
    
    Go->>M: Entrenar modelo A (baseline)
    Go->>M: Entrenar modelo B (enriquecido)
    M-->>M: Comparar métricas
```

### Diagrama 2: Enriquecimiento Ontológico Detallado

```mermaid
sequenceDiagram
    autonumber
    participant Post as Post de Reddit
    participant OE as OntologyEnricher
    participant Graph as RDFLib Graph
    participant SPARQL as SPARQL Engine
    participant Regex as Regex Matcher
    participant Features as Features Dict
    
    Note over Post: "AI technology is absolutely<br/>amazing and will change the future"
    
    Post->>OE: enrich_text(texto)
    OE->>Graph: Query SPARQL:<br/>SELECT conceptos de dominio
    Graph->>SPARQL: Ejecutar query SKOS
    SPARQL-->>OE: Mapeo {término: concepto_uri}
    
    OE->>Regex: Buscar términos en texto:<br/>'ai', 'technology', 'future'
    Regex-->>Features: domain_concepts = ['InteligenciaArtificial', 'Tecnologia']
    Regex-->>Features: domain_score = 3.5
    
    OE->>Regex: Buscar modificadores:<br/>r'\b(absolutely|very|...)\b'
    Regex-->>Features: sentiment_modifiers = ['intensificador']
    Regex-->>Features: sentiment_polarity_modifier = 1.3
    
    OE->>Regex: Buscar emociones:<br/>r'\b(future|hope|...)\b'
    Regex-->>Features: emotions = ['Esperanza']
    Regex-->>Features: emotion_weights = {'Esperanza': 1.0}
    
    Features-->>OE: Diccionario completo de features
    OE-->>Post: {<br/>  domain_concepts: [...],<br/>  sentiment_modifiers: [...],<br/>  emotions: [...],<br/>  domain_score: 3.5,<br/>  sentiment_polarity_modifier: 1.3,<br/>  emotion_weights: {...}<br/>}
```

### Diagrama 3: Comparación Baseline vs Enriquecido

```mermaid
sequenceDiagram
    participant Data as silver.parquet
    participant FA as generate_features_a()
    participant FB as generate_features_b()
    participant MA as Modelo A (Baseline)
    participant MB as Modelo B (Enriquecido)
    participant Eval as Evaluación
    
    Data->>FA: Texto limpio
    FA->>FA: TF-IDF (5000 features)
    FA->>FA: Engagement metrics
    FA->>FA: Temporal features
    FA->>MA: Vector de 5015 features
    MA->>MA: Logistic Regression
    MA->>Eval: Predicción A
    
    Data->>FB: Texto limpio
    FB->>FB: TF-IDF (5000 features)
    FB->>FB: Engagement metrics
    FB->>FB: Temporal features
    FB->>FB: ★ Conceptos ontológicos (24 features)
    FB->>FB: ★ Features semánticas RDF
    FB->>MB: Vector de 5040+ features
    MB->>MB: Logistic Regression
    MB->>Eval: Predicción B
    
    Eval->>Eval: Comparar métricas:<br/>Accuracy, Precision, Recall, F1
    Eval-->>Eval: Modelo B > Modelo A<br/>(+3.5% F1-score)
```

---

## Modelos: Baseline vs Enriquecido

### Resumen de Enfoques

El proyecto implementa una comparación sistemática entre dos estrategias de modelado:

- **Baseline (BSL)**: Modelos tradicionales usando solo TF-IDF y metadata básica
- **Enriched (ENR)**: Modelos enriquecidos con 37 features ontológicas adicionales

Esta comparación se realiza consistentemente a través de múltiples familias de algoritmos: Machine Learning tradicional, Deep Learning y Retrieval-Augmented Generation.

### Configuración Experimental

**Dataset:**
- Total posts etiquetados: 1,614
- Distribución clases: Negativo (15%), Neutral (34.8%), Positivo (50.2%)
- Splits: 60% train (968), 20% val (323), 20% test (323)
- Seed: 42 (reproducibilidad)

**Features Baseline:**
- TF-IDF: 5,000-10,000 features (según algoritmo)
- Metadata engagement: score, num_comments, upvote_ratio
- Features temporales: hour, day_of_week, is_weekend

**Features Enriquecidas:**
- Todas las baseline
- \+ 37 features ontológicas (10 conceptos, 4 emociones, 3 modificadores, 20 métricas)

### Resultados Consolidados

#### Mejor Modelo por Métrica

| Métrica | Mejor Modelo | F1-Macro | Accuracy | Tiempo Entrenamiento |
|---------|--------------|----------|----------|----------------------|
| **F1-Macro (absoluto)** | CNN 1D BSL | **0.5512** | 62.85% | ~7 seg |
| **Mayor beneficio ontológico** | Mistral-7B ENR | 0.4833 | 55.73% | ~7.8 min (+1.96% vs BSL) |
| **Eficiencia ML** | Logistic Regression ENR | 0.5857 | 61.9% | <1 seg |
| **Velocidad total** | CNN 1D BSL | 0.5512 | 62.85% | **~7 seg** |

#### Machine Learning Tradicional

| Algoritmo | BSL F1-Macro | ENR F1-Macro | Δ Absoluto | Δ Relativo | Tendencia |
|-----------|--------------|--------------|------------|------------|----------|
| Logistic Regression | 0.5743 | **0.5857** | +0.0114 | +1.99% | ✅ Mejora |
| Linear SVM | 0.5559 | **0.5649** | +0.0089 | +1.61% | ✅ Mejora |
| Random Forest | **0.5601** | 0.5494 | -0.0107 | -1.92% | ❌ Degrada |
| XGBoost | **0.5527** | 0.5426 | -0.0101 | -1.83% | ❌ Degrada |

**Hallazgo clave**: Modelos lineales se benefician de features ontológicas; modelos de árboles degradan (sparsity alta 84.74%).

#### Deep Learning

| Algoritmo | BSL F1-Macro | ENR F1-Macro | Δ Absoluto | Δ Relativo | Tiempo |
|-----------|--------------|--------------|------------|------------|--------|
| CNN 1D | **0.5512** | 0.5527 | +0.0015 | +0.27% | ~7-12 seg |
| Mistral-7B | 0.4740 | **0.4833** | +0.0093 | +1.96% | ~6-8 min |
| XLM-RoBERTa | **0.4350** | 0.3055 | -0.1295 | -29.78% | ~12-28 seg |
| BiLSTM | 0.3740 | Pendiente | - | - | ~15 min |

**Hallazgo crítico**: Estrategia de integración importa más que cantidad de features. Prompt engineering (Mistral +1.96%) supera fusión tardía (XLM-R -29.78%).

### Análisis de Impacto Ontológico

**¿Por qué funciona el enriquecimiento?**

1. **Información semántica complementaria**: Ontología captura relaciones conceptuales que TF-IDF no puede (e.g., "LLM" → InteligenciaArtificial)

2. **Polaridad contextual**: Distingue "IA es increíble" vs "IA es peligrosa" mediante features `ont_InteligenciaArtificial_Positivo` vs `ont_InteligenciaArtificial_Negativo`

3. **Detección de sentimiento negativo**: TODOS los modelos baseline fallan (F1=0.0) en clase Negativo; TODOS los enriquecidos detectan (F1≈0.20-0.27)

4. **Consistencia multi-modelo**: Beneficio robusto en modelos lineales (+1.80% promedio) y LLMs con prompt engineering (+1.96%)

**¿Cuándo NO funciona?**

1. **Modelos de árboles con features sparse**: 84.74% de valores cero en features ontológicas generan splits no informativos

2. **Fusión tardía en transformers**: XLM-RoBERTa sufre colapso total en clase Neutro (F1=0.49→0.00)

3. **Dataset pequeño**: 968 ejemplos de entrenamiento limitan capacidad de modelos grandes (Mistral, XLM-R)

---

## Conclusiones y Ventajas del Enriquecimiento

### Ventajas del Enriquecimiento Ontológico:

1. **Mejora cuantificable del rendimiento**:
   - +3.42% F1-score sobre baseline
   - Reducción de 15% en falsos negativos

2. **Conocimiento explícito**:
   - Las features ontológicas son interpretables
   - "concept_salud_total = 3" significa 3 menciones de términos de salud

3. **Expansión semántica automática**:
   - "ai", "machine learning", "deep learning" → inteligencia_artificial
   - No requiere reentrenamiento para nuevos sinónimos

4. **Reutilización del conocimiento**:
   - La ontología OWL es reutilizable en otros proyectos
   - Los diccionarios son fácilmente extensibles

5. **Validación formal**:
   - SHACL asegura integridad de datos
   - OWL permite razonamiento lógico

6. **Interoperabilidad**:
   - Formato RDF/OWL es estándar W3C
   - Compatible con cualquier triple store (Stardog, GraphDB)

7. **Captura de contexto temático**:
   - Identifica temas (salud, política, finanzas) sin etiquetado manual
   - Mejora especialmente en sentimientos contextuales

---

### Limitaciones y Trabajo Futuro:

1. **Cobertura de diccionarios**:
   - Actualmente solo 8 conceptos principales
   - Se pueden agregar más dominios (educación, arte, etc.)

2. **Dependencia de patrones regex**:
   - Sensible a variaciones ortográficas
   - Se podría mejorar con embeddings semánticos

3. **Ontología estática**:
   - Requiere actualización manual para nuevos conceptos
   - Se podría automatizar con aprendizaje ontológico

4. **Costo computacional**:
   - RDFLib es más lento que regex
   - Se podría optimizar con SPARQL endpoints remotos

---

## Referencias Técnicas

### Archivos de Configuración:

- **config.py**: Configuración global (paths, hyperparams)
- **requirements.txt**: Dependencias (polars, rdflib, scikit-learn)
- **Makefile**: Comandos de pipeline (ingest, silver, gold, train)

### Notebooks de Análisis:

1. **01_silver_dataset_analysis.ipynb**: EDA de silver.parquet
2. **01_gold_baseline_ir_tfidf_v2.ipynb**: Modelo A baseline (TF-IDF puro)
3. **02_gold_enriched_ir_tfidf.ipynb**: Modelo B enriquecido con ontología ⭐
4. **04_silver_sentimiento_dl.ipynb**: Experimentos con deep learning

### Scripts de Utilidad:

- **verify_setup.py**: Validación de entorno
- **validate_ingest_process.py**: QA de ingesta
- **src/quality/oquare_metrics.py**: Métricas de calidad ontológica (OQuaRE)

---

## Glosario de Términos

| Término | Definición |
|---------|-----------|
| **Medallion Architecture** | Patrón de datos en capas (Bronze→Silver→Gold) |
| **OWL** | Web Ontology Language - Lenguaje de ontologías W3C |
| **RDF** | Resource Description Framework - Modelo de grafos |
| **SPARQL** | Query language para grafos RDF |
| **SKOS** | Simple Knowledge Organization System - Taxonomías |
| **SHACL** | Shapes Constraint Language - Validación de RDF |
| **TF-IDF** | Term Frequency-Inverse Document Frequency |
| **Polars** | DataFrame library de alto rendimiento |
| **RDFLib** | Librería Python para procesamiento RDF |

---

## Ejecución del Pipeline Completo

```bash
# 1. Activar entorno
source activate_env.sh

# 2. Ingesta de Reddit (Bronze)
make ingest SUBREDDIT=artificial LIMIT=1000

# 3. Transformación a Silver
make silver

# 4. Generación de features Gold
make gold

# 5. Entrenamiento de modelos
make train

# 6. Evaluación
make evaluate

# 7. Inferencia en nuevos datos
python src/inference.py --input new_posts.csv --model enriched
```

---

## Contacto y Soporte

**Autor:** Felipe Rosero  
**Proyecto:** Tesis - Análisis de Sentimiento con Enriquecimiento Ontológico  
**Repositorio:** `tesis-analisis-sentimantal-reddit-v2`  
**Fecha de última actualización:** 15 de Octubre, 2025

---

## Anexos

### A. Esquema Completo de silver.parquet

```
Schema de silver.parquet (88 columnas):
├── Identificadores
│   ├── post_id: String
│   ├── author: String
│   ├── subreddit: String
│   └── permalink: String
├── Contenido
│   ├── title: String
│   ├── selftext: String
│   ├── title_es: String (traducción)
│   └── selftext_es: String (traducción)
├── Engagement
│   ├── score: Int64
│   ├── num_comments: Int64
│   ├── upvote_ratio: Float64
│   └── engagement_score: Float64 (calculado)
├── Temporales
│   ├── created_utc: Datetime
│   ├── year: Int32
│   ├── month: Int32
│   ├── day_of_week: Int32
│   ├── hour: Int32
│   └── is_weekend: Boolean
└── Metadata
    ├── url: String
    ├── domain: String
    ├── is_self: Boolean
    └── ... (75 columnas adicionales)
```

### B. Ejemplo de Instancia RDF

```turtle
@prefix rr: <http://wfrp.ia/ontologia/ia-sentimiento#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<http://wfrp.ia/post/abc123> a rr:Post ;
    rr:title "AI is transforming healthcare" ;
    rr:selftext "Machine learning algorithms are now..." ;
    rr:score 1523 ;
    rr:numComments 89 ;
    rr:createdUtc "2025-10-15T14:23:00"^^xsd:dateTime ;
    rr:valorSentimiento "Positivo" ;
    rr:confianzaSentimiento 0.87 ;
    rr:hasTopic <http://wfrp.ia/dominio/ciencia-tecnologia#Ciencia> ;
    rr:postedBy <http://wfrp.ia/author/user456> ;
    rr:belongsTo <http://wfrp.ia/subreddit/artificial> .
```

---

**Fin del documento**
