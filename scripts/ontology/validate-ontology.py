#!/usr/bin/env python3
"""
Script de validación SHACL para ontología de Reddit
"""

import sys
from pathlib import Path
from rdflib import Graph
from pyshacl import validate
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def validate_ontology():
    """
    Valida las instancias RDF contra las formas SHACL
    """
    
    # Rutas desde raíz del proyecto
    project_root = Path(__file__).parent.parent.parent
    
    # Archivos de entrada
    shapes_file = project_root / "data/gold/rdf/ontology/shapes.ttl"
    data_file = project_root / "data/gold/rdf/instances/posts/posts.ttl"
    ontology_file = project_root / "data/gold/rdf/ontology/reddit-ontology.ttl"
    
    # Verificar que existan los archivos
    for file_path in [shapes_file, data_file, ontology_file]:
        if not file_path.exists():
            logger.error(f"Archivo no encontrado: {file_path}")
            return False
    
    try:
        # Cargar grafo de datos
        logger.info(f"Cargando datos desde {data_file}")
        data_graph = Graph()
        data_graph.parse(data_file, format="turtle")
        logger.info(f"Cargados {len(data_graph)} triples de datos")
        
        # Cargar ontología
        logger.info(f"Cargando ontología desde {ontology_file}")
        data_graph.parse(ontology_file, format="turtle")
        logger.info(f"Total triples después de cargar ontología: {len(data_graph)}")
        
        # Cargar formas SHACL
        logger.info(f"Cargando formas SHACL desde {shapes_file}")
        shapes_graph = Graph()
        shapes_graph.parse(shapes_file, format="turtle")
        logger.info(f"Cargadas {len(shapes_graph)} formas SHACL")
        
        # Ejecutar validación
        logger.info("Ejecutando validación SHACL...")
        conforms, results_graph, results_text = validate(
            data_graph,
            shacl_graph=shapes_graph,
            ont_graph=None,
            inference='rdfs',
            abort_on_first=False,
            allow_infos=False,
            allow_warnings=False,
            meta_shacl=False,
            advanced=False,
            js=False,
            debug=False
        )
        
        # Mostrar resultados
        logger.info(f"Validación SHACL completada")
        logger.info(f"Conforms: {conforms}")
        
        if conforms:
            logger.info("✅ Todas las formas SHACL se cumplen correctamente")
            return True
        else:
            logger.warning("❌ Se encontraron violaciones SHACL:")
            print("\nResultados de validación:")
            print(results_text)
            
            # Guardar resultados detallados
            results_file = project_root / "data/gold/rdf/validation-results.ttl"
            logger.info(f"Guardando resultados detallados en {results_file}")
            results_graph.serialize(destination=results_file, format="turtle")
            
            return False
            
    except Exception as e:
        logger.error(f"Error durante la validación: {e}")
        return False

def main():
    """Función principal"""
    logger.info("Iniciando validación SHACL de ontología Reddit")
    
    success = validate_ontology()
    
    if success:
        logger.info("Validación completada exitosamente")
        sys.exit(0)
    else:
        logger.error("Validación falló")
        sys.exit(1)

if __name__ == "__main__":
    main()
