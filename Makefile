venv:
	python -m venv .venv && . .venv/bin/activate && pip install -U pip && pip install -r requirements.txt

ingest:
	. .venv/bin/activate && python -m src.ingest

silver:
	. .venv/bin/activate && python -m src.silver

features:
	. .venv/bin/activate && python -m src.gold_features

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
