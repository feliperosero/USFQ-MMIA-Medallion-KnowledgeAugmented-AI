"""
Módulo de enriquecimiento semántico usando ontología RDF.

Este módulo proporciona la clase OntologyEnricher para extraer features ontológicas
de texto usando la ontología completa (rr-core.ttl + módulos sentiment, domain, shapes).

Autor: Felipe Rosero
Proyecto: Análisis de Sentimiento en Reddit sobre IA
Fecha: Noviembre 2025
"""

import re
from pathlib import Path
from typing import Dict, List, Optional

import rdflib
from rdflib import Graph, Literal, Namespace
from rdflib.plugins.sparql import prepareQuery


class OntologyEnricher:
    """
    Clase principal para enriquecimiento semántico usando la ontología completa.
    
    Integra rr-core.ttl + módulos (sentiment, domain, shapes) para extraer
    37 features ontológicas numéricas de texto.
    
    Features generadas:
    - 10 one-hot para conceptos de dominio top
    - 3 one-hot para modificadores de sentimiento  
    - 4 one-hot para emociones
    - 3 contadores (num_domain_concepts, num_modifiers, num_emotions)
    - 2 scores numéricos (domain_score, sentiment_polarity_modifier)
    - 4 pesos de emociones (Miedo, Esperanza, Entusiasmo, Escepticismo)
    - 11 features derivadas (interacciones y ratios)
    
    Total: 10 + 3 + 4 + 3 + 2 + 4 + 11 = 37 features
    
    Ejemplo de uso:
    >>> enricher = OntologyEnricher(ontology_dir="src/ontology/ontology_protege")
    >>> enricher.load_ontology()
    >>> features = enricher.enrich_text("AI is amazing")
    >>> print(len(features))  # 37
    """
    
    # Namespaces de la ontología
    RR = Namespace("http://wfrp.ia/ontologia/ia-sentimiento#")
    RRSENT = Namespace("http://wfrp.ia/sentimiento/core#")
    RRDOM = Namespace("http://wfrp.ia/dominio/ciencia-tecnologia#")
    SKOS = Namespace("http://www.w3.org/2004/02/skos/core#")
    SHACL = Namespace("https://www.w3.org/ns/shacl#")

    def __init__(self, ontology_dir: str):
        """
        Inicializar el enriquecedor ontológico.
        
        Args:
            ontology_dir: Ruta al directorio con los archivos TTL de la ontología
        """
        self.ontology_dir = Path(ontology_dir)
        self.graph = Graph()
        self.domain_concepts = {}
        self.sentiment_modifiers = {}
        self.emotion_patterns = {}
        self.domain_mapping = {}
        
        print("🏗️ Inicializando OntologyEnricher...")

    def load_ontology(self) -> None:
        """Cargar todos los archivos de ontología en un solo grafo RDF."""
        files = {
            "core": "rr-core.ttl",
            "sentiment": "rr-sentiment.ttl",
            "domain": "rr-domain.ttl",
            "shapes": "rr-shapes.ttl",
        }

        print("[DOCS] Cargando ontología completa...")

        for module, filename in files.items():
            file_path = self.ontology_dir / filename
            if file_path.exists():
                try:
                    self.graph.parse(file_path, format="turtle")
                    print(f"  [OK] {module}: {filename}")
                except Exception as e:
                    print(f"  [ERROR] {module}: Error - {e}")
            else:
                print(f"  [WARNING] {module}: Archivo no encontrado - {filename}")

        total_triples = len(self.graph)
        print(f"\n[TARGET] Ontología cargada: {total_triples} triples RDF")

        # Extraer mapeos para enriquecimiento
        self._extract_domain_concepts()
        self._extract_sentiment_modifiers()
        self._extract_emotion_patterns()

    def _extract_domain_concepts(self) -> None:
        """Extraer conceptos de dominio con sus etiquetas alternativas."""
        print("\n[SEARCH] Extrayendo conceptos de dominio...")

        query = prepareQuery(
            """
            SELECT ?concept ?prefLabel ?altLabel WHERE {
                ?concept a skos:Concept .
                ?concept skos:inScheme rrdom:ContextoCienciaTecnologia .
                ?concept skos:prefLabel ?prefLabel .
                OPTIONAL { ?concept skos:altLabel ?altLabel }
                FILTER(lang(?prefLabel) = "es" || lang(?prefLabel) = "en")
            }
        """,
            initNs={"skos": self.SKOS, "rrdom": self.RRDOM},
        )

        results = self.graph.query(query)

        for row in results:
            concept_uri = str(row.concept)
            pref_label = str(row.prefLabel).lower()
            alt_label = str(row.altLabel).lower() if row.altLabel else None

            # Mapeo de términos → conceptos
            self.domain_mapping[pref_label] = concept_uri
            if alt_label:
                self.domain_mapping[alt_label] = concept_uri

        print(f"  [STATS] {len(self.domain_mapping)} mapeos de dominio extraídos")

        # Mostrar algunos ejemplos
        examples = list(self.domain_mapping.items())[:5]
        for term, concept in examples:
            concept_name = concept.split("#")[-1]
            print(f"    '{term}' → {concept_name}")

    def _extract_sentiment_modifiers(self) -> None:
        """Extraer modificadores de polaridad (intensificadores, negaciones, atenuadores)."""
        print("\n[SEARCH] Extrayendo modificadores de sentimiento...")

        # Patrones básicos por tipo de modificador
        self.sentiment_modifiers = {
            "intensificador": {
                "patterns": [
                    r"\b(very|extremely|absolutely|totally|completely|definitely)\b",
                    r"\b(muy|extremadamente|totalmente|completamente|definitivamente)\b",
                ],
                "weight": 1.5,
                "concept": str(self.RRSENT.Intensificador),
            },
            "negacion": {
                "patterns": [
                    r"\b(not|no|never|nothing|none|neither|nor)\b",
                    r"\b(no|nunca|nada|ningún|tampoco)\b",
                ],
                "weight": -1.0,
                "concept": str(self.RRSENT.Negacion),
            },
            "atenuador": {
                "patterns": [
                    r"\b(somewhat|slightly|rather|fairly|quite)\b",
                    r"\b(algo|un poco|bastante|más o menos)\b",
                ],
                "weight": 0.7,
                "concept": str(self.RRSENT.Atenuador),
            },
        }

        print(f"  [STATS] {len(self.sentiment_modifiers)} tipos de modificadores definidos")
        for mod_type, data in self.sentiment_modifiers.items():
            print(f"    {mod_type}: peso={data['weight']}")

    def _extract_emotion_patterns(self) -> None:
        """Extraer patrones de emociones específicas."""
        print("\n[SEARCH] Extrayendo patrones de emociones...")

        self.emotion_patterns = {
            str(self.RRSENT.Miedo): {
                "patterns": [
                    r"\b(fear|afraid|scared|worried|concern|threat|danger|risk)\b",
                    r"\b(miedo|temor|preocupación|amenaza|peligro|riesgo)\b",
                ],
                "weight": 1.0,
            },
            str(self.RRSENT.Esperanza): {
                "patterns": [
                    r"\b(hope|optimistic|future|potential|opportunity|promise)\b",
                    r"\b(esperanza|optimista|futuro|potencial|oportunidad|promesa)\b",
                ],
                "weight": 1.0,
            },
            str(self.RRSENT.Entusiasmo): {
                "patterns": [
                    r"\b(exciting|amazing|awesome|incredible|fantastic|love)\b",
                    r"\b(emocionante|increíble|fantástico|genial|encanta)\b",
                ],
                "weight": 1.0,
            },
            str(self.RRSENT.Escepticismo): {
                "patterns": [
                    r"\b(doubt|skeptical|uncertain|questionable|suspicious)\b",
                    r"\b(duda|escéptico|incierto|cuestionable|sospechoso)\b",
                ],
                "weight": 1.0,
            },
        }

        print(f"  [STATS] {len(self.emotion_patterns)} tipos de emociones definidos")

    def enrich_text(self, text: str) -> Dict[str, float]:
        """
        Enriquecer texto con features ontológicas expandidas (37 features numéricas).
        
        Args:
            text: Texto a enriquecer
            
        Returns:
            Diccionario con 37 features ontológicas (todas float)
            
        Features generadas:
        - 10 one-hot para conceptos de dominio top
        - 3 one-hot para modificadores de sentimiento
        - 4 one-hot para emociones
        - 3 contadores (num_domain_concepts, num_modifiers, num_emotions)
        - 2 scores numéricos (domain_score, sentiment_polarity_modifier)
        - 4 pesos de emociones (Miedo, Esperanza, Entusiasmo, Escepticismo)
        - 11 features derivadas (interacciones y ratios)
        """
        text_lower = text.lower()
        
        # Estructuras auxiliares para detección
        detected_domain_concepts = []
        detected_modifiers = []
        detected_emotions = []
        domain_score = 0.0
        sentiment_polarity_modifier = 1.0
        emotion_weights_dict = {}

        # 1. Detectar conceptos de dominio
        for term, concept in self.domain_mapping.items():
            if term in text_lower:
                concept_name = concept.split("#")[-1]
                detected_domain_concepts.append(concept_name)
                # Dar más peso a conceptos específicos de IA
                if "artificial" in term or "intelligence" in term:
                    domain_score += 2.0
                elif "technology" in term or "futur" in term:
                    domain_score += 1.5
                else:
                    domain_score += 1.0

        # 2. Detectar modificadores de sentimiento
        for mod_type, data in self.sentiment_modifiers.items():
            for pattern in data["patterns"]:
                if re.search(pattern, text_lower, re.IGNORECASE):
                    detected_modifiers.append(mod_type)
                    if mod_type == "negacion":
                        sentiment_polarity_modifier *= -0.8
                    elif mod_type == "intensificador":
                        sentiment_polarity_modifier *= 1.3
                    elif mod_type == "atenuador":
                        sentiment_polarity_modifier *= 0.7

        # 3. Detectar emociones específicas
        for emotion, data in self.emotion_patterns.items():
            emotion_name = emotion.split("#")[-1]
            emotion_score = 0
            for pattern in data["patterns"]:
                matches = len(re.findall(pattern, text_lower, re.IGNORECASE))
                emotion_score += matches

            if emotion_score > 0:
                detected_emotions.append(emotion_name)
                emotion_weights_dict[emotion_name] = emotion_score * data["weight"]

        # ===== GENERAR 37 FEATURES NUMÉRICAS =====
        
        # Top 10 conceptos de dominio (one-hot)
        top_domain_concepts = [
            "InteligenciaArtificial", "AprendizajeAutomatico", "Tecnologia",
            "Futuro", "Datos", "Algoritmo", "Robot", "Automatizacion",
            "Etica", "Innovacion"
        ]
        
        features = {}
        for i, concept in enumerate(top_domain_concepts, 1):
            features[f"ont_domain_{i}_{concept}"] = float(concept in detected_domain_concepts)
        
        # Modificadores de sentimiento (one-hot)
        features["ont_mod_intensificador"] = float("intensificador" in detected_modifiers)
        features["ont_mod_negacion"] = float("negacion" in detected_modifiers)
        features["ont_mod_atenuador"] = float("atenuador" in detected_modifiers)
        
        # Emociones (one-hot)
        features["ont_emo_miedo"] = float("Miedo" in detected_emotions)
        features["ont_emo_esperanza"] = float("Esperanza" in detected_emotions)
        features["ont_emo_entusiasmo"] = float("Entusiasmo" in detected_emotions)
        features["ont_emo_escepticismo"] = float("Escepticismo" in detected_emotions)
        
        # Contadores
        features["ont_count_domain_concepts"] = float(len(detected_domain_concepts))
        features["ont_count_modifiers"] = float(len(detected_modifiers))
        features["ont_count_emotions"] = float(len(detected_emotions))
        
        # Scores numéricos
        features["ont_domain_score"] = float(domain_score)
        features["ont_sentiment_polarity_modifier"] = float(sentiment_polarity_modifier)
        
        # Pesos de emociones (4 features)
        features["ont_weight_miedo"] = float(emotion_weights_dict.get("Miedo", 0.0))
        features["ont_weight_esperanza"] = float(emotion_weights_dict.get("Esperanza", 0.0))
        features["ont_weight_entusiasmo"] = float(emotion_weights_dict.get("Entusiasmo", 0.0))
        features["ont_weight_escepticismo"] = float(emotion_weights_dict.get("Escepticismo", 0.0))
        
        # Features derivadas (11 features)
        # Ratios y densidades
        text_length = len(text.split())
        features["ont_domain_density"] = float(len(detected_domain_concepts) / max(text_length, 1))
        features["ont_modifier_density"] = float(len(detected_modifiers) / max(text_length, 1))
        features["ont_emotion_density"] = float(len(detected_emotions) / max(text_length, 1))
        
        # Interacciones entre features
        features["ont_domain_x_polarity"] = float(domain_score * sentiment_polarity_modifier)
        features["ont_emotion_x_polarity"] = float(len(detected_emotions) * abs(sentiment_polarity_modifier))
        
        # Complejidad semántica
        features["ont_semantic_richness"] = float(
            len(detected_domain_concepts) + len(detected_modifiers) + len(detected_emotions)
        )
        
        # Polaridad absoluta (indica intensidad sin dirección)
        features["ont_polarity_abs"] = float(abs(sentiment_polarity_modifier))
        
        # Dominancia de emociones positivas vs negativas
        positive_emotions = features["ont_weight_esperanza"] + features["ont_weight_entusiasmo"]
        negative_emotions = features["ont_weight_miedo"] + features["ont_weight_escepticismo"]
        features["ont_emotion_valence"] = float(positive_emotions - negative_emotions)
        
        # Ratio emociones/conceptos (captura balance emocional vs técnico)
        features["ont_emotion_concept_ratio"] = float(
            len(detected_emotions) / max(len(detected_domain_concepts), 1)
        )
        
        # Indicador de presencia ontológica (al menos 1 elemento detectado)
        features["ont_has_ontology_elements"] = float(
            len(detected_domain_concepts) > 0 or 
            len(detected_modifiers) > 0 or 
            len(detected_emotions) > 0
        )
        
        # Score compuesto (ponderado)
        features["ont_composite_score"] = float(
            (domain_score * 0.4) +
            (abs(sentiment_polarity_modifier) * 0.3) +
            (sum(emotion_weights_dict.values()) * 0.3)
        )
        
        return features
    
    def get_feature_names(self) -> List[str]:
        """
        Obtener lista ordenada de nombres de features generadas.
        
        Returns:
            Lista con los 37 nombres de features en orden consistente
        """
        # Generar un texto dummy para obtener las keys
        dummy_features = self.enrich_text("dummy text")
        return list(dummy_features.keys())
