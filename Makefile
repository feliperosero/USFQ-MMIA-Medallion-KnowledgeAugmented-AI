venv:
	python -m venv .venv && . .venv/bin/activate && pip install -U pip && pip install -r requirements.txt

ingest:
	. .venv/bin/activate && python -m src.ingest

silver:
	. .venv/bin/activate && python -m src.silver

features:
	. .venv/bin/activate && python -m src.gold_features

semantic-check:
	@echo "🔄 Ejecutando pipeline de validación semántica completo..."
	python src/ontology/rdf_generator.py
	python scripts/ontology/validate-ontology.py  
	python src/quality/oquare_metrics.py
	python src/ontology/sparql_queries.py
	@echo "✅ Pipeline de validación semántica completado exitosamente"

predict_A:
	. .venv/bin/activate && python -m src.predict_A

predict_B:
	. .venv/bin/activate && python -m src.predict_B

metrics:
	. .venv/bin/activate && python -m src.metrics_ab

all_once: ingest silver features predict_A predict_B metrics

notebook:
	. .venv/bin/activate && jupyter lab

clean:
	rm -rf data/bronze/*.parquet data/silver/*.parquet data/gold/*.parquet data/reports/* models/*.pkl

.PHONY: venv ingest silver features semantic-check predict_A predict_B metrics all_once notebook clean
