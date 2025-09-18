# Makefile para el proyecto de análisis sentimental de Reddit
# Configuración adaptada para entorno conda/python existente

# Variables de configuración
PROJECT_DIR := $(shell pwd)
PYTHON_EXE := "$(PROJECT_DIR)/.venv/bin/python"

# Función para verificar si activate existe
ACTIVATE_SCRIPT := $(wildcard .venv/bin/activate)
ifdef ACTIVATE_SCRIPT
    ENV_CMD := . .venv/bin/activate &&
else
    ENV_CMD := 
endif

venv:
	python -m venv .venv && . .venv/bin/activate && pip install -U pip && pip install -r requirements.txt

ingest:
	@echo "🚀 Iniciando proceso de ingesta de datos..."
	$(ENV_CMD) $(PYTHON_EXE) -m src.ingest
	@echo "✅ Proceso de ingesta completado"

silver:
	@echo "🔄 Procesando datos a zona Silver..."
	$(ENV_CMD) $(PYTHON_EXE) -m src.silver
	@echo "✅ Procesamiento Silver completado"

features:
	@echo "⚙️ Generando características Gold..."
	$(ENV_CMD) $(PYTHON_EXE) -m src.gold_features
	@echo "✅ Características Gold generadas"

semantic-check:
	@echo "🔄 Ejecutando pipeline de validación semántica completo..."
	$(ENV_CMD) $(PYTHON_EXE) src/ontology/rdf_generator.py
	$(ENV_CMD) $(PYTHON_EXE) scripts/ontology/validate-ontology.py  
	$(ENV_CMD) $(PYTHON_EXE) src/quality/oquare_metrics.py
	$(ENV_CMD) $(PYTHON_EXE) src/ontology/sparql_queries.py
	@echo "✅ Pipeline de validación semántica completado exitosamente"

predict_A:
	@echo "🎯 Ejecutando predicción del Modelo A..."
	$(ENV_CMD) $(PYTHON_EXE) -m src.predict_A
	@echo "✅ Predicción Modelo A completada"

predict_B:
	@echo "🎯 Ejecutando predicción del Modelo B..."
	$(ENV_CMD) $(PYTHON_EXE) -m src.predict_B
	@echo "✅ Predicción Modelo B completada"

metrics:
	@echo "📊 Calculando métricas comparativas..."
	$(ENV_CMD) $(PYTHON_EXE) -m src.metrics_ab
	@echo "✅ Métricas calculadas"

all_once: ingest silver features predict_A predict_B metrics

notebook:
	@echo "📓 Abriendo Jupyter Lab..."
	$(ENV_CMD) $(PYTHON_EXE) -m jupyter lab
	
# Pipeline completo de validación
validate: 
	@echo "🧪 Validando configuración del entorno..."
	$(ENV_CMD) $(PYTHON_EXE) verify_setup.py
	@echo "✅ Validación completada"

# Validar proceso de ingesta específicamente
validate-ingest:
	@echo "🔍 Validando proceso de ingesta..."
	$(ENV_CMD) $(PYTHON_EXE) validate_ingest_process.py
	@echo "📊 Reporte disponible en: REPORTE_VALIDACION_INGESTA.md"

# Ayuda
help:
	@echo "🚀 Comandos disponibles para el proyecto de análisis sentimental:"
	@echo ""
	@echo "  make ingest       - Ejecuta la ingesta de datos (Bronze)"
	@echo "  make silver       - Procesa datos a zona Silver"
	@echo "  make features     - Genera características Gold"
	@echo "  make semantic-check - Valida ontología y semántica"
	@echo "  make predict_A    - Ejecuta predicción Modelo A"
	@echo "  make predict_B    - Ejecuta predicción Modelo B" 
	@echo "  make metrics      - Calcula métricas comparativas"
	@echo "  make all_once     - Ejecuta pipeline completo"
	@echo "  make notebook     - Abre Jupyter Lab"
	@echo "  make validate     - Valida configuración del entorno"
	@echo "  make validate-ingest - Valida proceso de ingesta específicamente"
	@echo "  make clean        - Limpia archivos generados"
	@echo "  make help         - Muestra esta ayuda"
	@echo ""
	@echo "🔧 Variables disponibles:"
	@echo "  SHOW_PROGRESS=true  - Muestra progreso detallado"
	@echo ""
	@echo "📘 Ejemplo: SHOW_PROGRESS=true make ingest"

clean:
	@echo "🧹 Limpiando archivos generados..."
	rm -rf data/bronze/*.parquet data/silver/*.parquet data/gold/*.parquet data/reports/* models/*.pkl
	@echo "✅ Limpieza completada"

.PHONY: venv ingest silver features semantic-check predict_A predict_B metrics all_once notebook validate validate-ingest help clean
