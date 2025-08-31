#!/usr/bin/env python3
"""
Métricas de calidad OQuaRE (proxy)
Calcula conteos y métricas básicas de calidad ontológica
"""

from rdflib import Graph, Namespace, RDF, RDFS, OWL
from pathlib import Path
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Namespaces
RR = Namespace("http://example.org/reddit-ontology#")
RT = Namespace("http://example.org/reddit-topics#")

def calculate_oquare_metrics():
    """
    Calcula métricas proxy de OQuaRE
    
    Métricas implementadas:
    - RROnto: Relationships Richness (relaciones por entidad)  
    - AROnto: Attribute Richness (atributos por entidad)
    - INROnto: Inheritance Richness (profundidad de herencia)
    """
    
    # Rutas
    project_root = Path(__file__).parent.parent.parent
    ontology_file = project_root / "data/gold/rdf/ontology/reddit-ontology.ttl"
    instances_file = project_root / "data/gold/rdf/instances/posts/posts.ttl"
    
    if not ontology_file.exists():
        logger.error(f"Archivo de ontología no encontrado: {ontology_file}")
        return False
    
    if not instances_file.exists():
        logger.error(f"Archivo de instancias no encontrado: {instances_file}")
        return False
    
    try:
        # Cargar ontología
        logger.info(f"Cargando ontología desde {ontology_file}")
        onto_graph = Graph()
        onto_graph.parse(ontology_file, format="turtle")
        
        # Cargar instancias
        logger.info(f"Cargando instancias desde {instances_file}")
        inst_graph = Graph()
        inst_graph.parse(instances_file, format="turtle")
        
        logger.info("Calculando métricas OQuaRE...")
        
        # ===== CONTEOS BÁSICOS =====
        
        # Contar clases
        classes_query = """
        PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
        PREFIX owl: <http://www.w3.org/2002/07/owl#>
        SELECT (COUNT(?class) AS ?count)
        WHERE {
            ?class a owl:Class .
        }
        """
        classes_count = int(list(onto_graph.query(classes_query))[0][0])
        
        # Contar propiedades objeto
        object_props_query = """
        PREFIX owl: <http://www.w3.org/2002/07/owl#>
        SELECT (COUNT(?prop) AS ?count)
        WHERE {
            ?prop a owl:ObjectProperty .
        }
        """
        object_props_count = int(list(onto_graph.query(object_props_query))[0][0])
        
        # Contar propiedades de datos
        data_props_query = """
        PREFIX owl: <http://www.w3.org/2002/07/owl#>
        SELECT (COUNT(?prop) AS ?count)
        WHERE {
            ?prop a owl:DatatypeProperty .
        }
        """
        data_props_count = int(list(onto_graph.query(data_props_query))[0][0])
        
        # Contar instancias
        instances_query = """
        PREFIX rr: <http://example.org/reddit-ontology#>
        SELECT (COUNT(?instance) AS ?count)
        WHERE {
            ?instance a rr:Post .
        }
        """
        instances_count = int(list(inst_graph.query(instances_query))[0][0])
        
        # Contar relaciones jerárquicas
        subclass_query = """
        PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
        SELECT (COUNT(?relation) AS ?count)
        WHERE {
            ?subclass rdfs:subClassOf ?superclass .
            BIND(?subclass AS ?relation)
        }
        """
        subclass_count = int(list(onto_graph.query(subclass_query))[0][0])
        
        # ===== MÉTRICAS OQuaRE =====
        
        # RROnto: Relationships Richness 
        # Fórmula: Total de relaciones / Total de entidades
        total_relations = object_props_count + subclass_count
        total_entities = classes_count + instances_count
        rr_onto = total_relations / total_entities if total_entities > 0 else 0
        
        # AROnto: Attribute Richness
        # Fórmula: Total de propiedades de datos / Total de clases
        ar_onto = data_props_count / classes_count if classes_count > 0 else 0
        
        # INROnto: Inheritance Richness 
        # Fórmula: Número de relaciones de herencia / Total de clases
        inr_onto = subclass_count / classes_count if classes_count > 0 else 0
        
        # ===== RESULTADOS =====
        
        print("\n" + "="*60)
        print("MÉTRICAS OQuaRE - ONTOLOGÍA REDDIT")
        print("="*60)
        
        print("\nCONTEOS BÁSICOS:")
        print(f"  Classes:                    {classes_count}")
        print(f"  Object Properties:          {object_props_count}")
        print(f"  Datatype Properties:        {data_props_count}")
        print(f"  Instances (Posts):          {instances_count}")
        print(f"  Subclass Relations:         {subclass_count}")
        print(f"  Total Relations:            {total_relations}")
        print(f"  Total Entities:             {total_entities}")
        
        print("\nMÉTRICAS OQuaRE:")
        print(f"  RROnto (Relationships):     {rr_onto:.4f}")
        print(f"  AROnto (Attributes):        {ar_onto:.4f}")
        print(f"  INROnto (Inheritance):      {inr_onto:.4f}")
        
        print("\nINTERPRETACIÓN:")
        print(f"  - Cada entidad tiene en promedio {rr_onto:.2f} relaciones")
        print(f"  - Cada clase tiene en promedio {ar_onto:.2f} atributos")
        print(f"  - {inr_onto:.1%} de las clases participan en herencia")
        
        print("\n" + "="*60)
        
        logger.info("Métricas OQuaRE calculadas exitosamente")
        return True
        
    except Exception as e:
        logger.error(f"Error calculando métricas OQuaRE: {e}")
        return False

def main():
    """Función principal"""
    logger.info("Iniciando cálculo de métricas OQuaRE")
    
    success = calculate_oquare_metrics()
    
    if success:
        logger.info("Cálculo completado exitosamente")
        return 0
    else:
        logger.error("Cálculo falló")
        return 1

if __name__ == "__main__":
    import sys
    sys.exit(main())
