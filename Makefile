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

install-dependences:
	python -m venv .venv && . .venv/bin/activate && pip install -U pip && pip install -r requirements.txt

bronze:
	@echo "🚀 Iniciando proceso de ingesta de datos..."
	$(ENV_CMD) $(PYTHON_EXE) -m src.ingest
	@echo "✅ Proceso de ingesta completado"

silver:
	@echo "🔄 Procesando datos a zona Silver..."
	$(ENV_CMD) $(PYTHON_EXE) -m src.silver
	@echo "✅ Procesamiento Silver completado"

gold:
	@echo "⚙️ Procesando datos en la zona Gold con enriquecimiento ontológico..."
	$(ENV_CMD) $(PYTHON_EXE) -m src.gold_enrichment
	@echo "✅ Características Gold generadas"

# ============================================================================
# MODELOS BASELINE (BSL)
# ============================================================================

# Modelos ML Baseline
bsl-ml-lr:
	@echo "🤖 Ejecutando BSL: Logistic Regression..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/BSL_ML_gld_tfidf_lr_01.ipynb --inplace
	@echo "✅ BSL Logistic Regression completado"

bsl-ml-rf:
	@echo "🤖 Ejecutando BSL: Random Forest..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/BSL_ML_gld_tfidf_rf_02.ipynb --inplace
	@echo "✅ BSL Random Forest completado"

bsl-ml-xgb:
	@echo "🤖 Ejecutando BSL: XGBoost..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/BSL_ML_gld_tfidf_xgb_03.ipynb --inplace
	@echo "✅ BSL XGBoost completado"

bsl-ml-svm:
	@echo "🤖 Ejecutando BSL: SVM..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/BSL_ML_gld_tfidf_svm_04.ipynb --inplace
	@echo "✅ BSL SVM completado"

# Modelos DL Baseline
bsl-dl-bilstm:
	@echo "🧠 Ejecutando BSL: BiLSTM..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/BSL_DL_gld_bilstm_01.ipynb --inplace
	@echo "✅ BSL BiLSTM completado"

bsl-dl-cnn:
	@echo "🧠 Ejecutando BSL: CNN1D..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/BSL_DL_gld_cnn1d_02.ipynb --inplace
	@echo "✅ BSL CNN1D completado"

bsl-dl-mistral:
	@echo "🧠 Ejecutando BSL: Mistral..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/BSL_DL_gld_mistral_03.ipynb --inplace
	@echo "✅ BSL Mistral completado"

bsl-dl-xlmr:
	@echo "🧠 Ejecutando BSL: XLM-RoBERTa..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/BSL_DL_gld_xlmr_05.ipynb --inplace
	@echo "✅ BSL XLM-RoBERTa completado"

# RAG Baseline
bsl-rag-llama:
	@echo "🦙 Ejecutando BSL: RAG LLaMA3..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/BSL_RAG_gld_llama3_01.ipynb --inplace
	@echo "✅ BSL RAG LLaMA3 completado"

# Ejecutar todos los modelos ML Baseline
bsl-ml: bsl-ml-lr bsl-ml-rf bsl-ml-xgb bsl-ml-svm
	@echo "✅ Todos los modelos ML Baseline completados"

# Ejecutar todos los modelos DL Baseline
bsl-dl: bsl-dl-bilstm bsl-dl-cnn bsl-dl-mistral bsl-dl-xlmr
	@echo "✅ Todos los modelos DL Baseline completados"

# Ejecutar todos los modelos Baseline
run-bsl: bsl-ml bsl-dl bsl-rag-llama
	@echo "✅ Todos los modelos Baseline completados"

# ============================================================================
# MODELOS ENRIQUECIDOS (ENR)
# ============================================================================

# Modelos ML Enriquecidos
enr-ml-lr:
	@echo "🤖 Ejecutando ENR: Logistic Regression..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/ENR_ML_gld_tfidf_lr_01.ipynb --inplace
	@echo "✅ ENR Logistic Regression completado"

enr-ml-rf:
	@echo "🤖 Ejecutando ENR: Random Forest..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/ENR_ML_gld_tfidf_rf_02.ipynb --inplace
	@echo "✅ ENR Random Forest completado"

enr-ml-xgb:
	@echo "🤖 Ejecutando ENR: XGBoost..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/ENR_ML_gld_tfidf_xgb_03.ipynb --inplace
	@echo "✅ ENR XGBoost completado"

enr-ml-svm:
	@echo "🤖 Ejecutando ENR: SVM..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/ENR_ML_gld_tfidf_svm_04.ipynb --inplace
	@echo "✅ ENR SVM completado"

# Modelos DL Enriquecidos
enr-dl-bilstm:
	@echo "🧠 Ejecutando ENR: BiLSTM..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/ENR_DL_gld_bilstm_01.ipynb --inplace
	@echo "✅ ENR BiLSTM completado"

enr-dl-cnn:
	@echo "🧠 Ejecutando ENR: CNN1D..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/ENR_DL_gld_cnn1d_02.ipynb --inplace
	@echo "✅ ENR CNN1D completado"

enr-dl-mistral:
	@echo "🧠 Ejecutando ENR: Mistral..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/ENR_DL_gld_mistral_03.ipynb --inplace
	@echo "✅ ENR Mistral completado"

enr-dl-xlmr:
	@echo "🧠 Ejecutando ENR: XLM-RoBERTa..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/ENR_DL_gld_xlmr_05.ipynb --inplace
	@echo "✅ ENR XLM-RoBERTa completado"

# RAG Enriquecido
enr-rag-llama:
	@echo "🦙 Ejecutando ENR: RAG LLaMA3..."
	$(ENV_CMD) jupyter nbconvert --to notebook --execute notebooks/ENR_RAG_gld_llama3_01.ipynb --inplace
	@echo "✅ ENR RAG LLaMA3 completado"

# Ejecutar todos los modelos ML Enriquecidos
enr-ml: enr-ml-lr enr-ml-rf enr-ml-xgb enr-ml-svm
	@echo "✅ Todos los modelos ML Enriquecidos completados"

# Ejecutar todos los modelos DL Enriquecidos
enr-dl: enr-dl-bilstm enr-dl-cnn enr-dl-mistral enr-dl-xlmr
	@echo "✅ Todos los modelos DL Enriquecidos completados"

# Ejecutar todos los modelos Enriquecidos
run-enr: enr-ml enr-dl enr-rag-llama
	@echo "✅ Todos los modelos Enriquecidos completados"

# ============================================================================
# EJECUTAR TODOS LOS MODELOS
# ============================================================================

run-all-models: run-bsl run-enr
	@echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
	@echo "✅ TODOS LOS MODELOS (BSL + ENR) COMPLETADOS"
	@echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Validación completa de nomenclatura
validate-nomenclature: validate-notebooks validate-artifacts validate-no-legacy
	@echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
	@echo "✅ VALIDACIÓN COMPLETA DE NOMENCLATURA EXITOSA"
	@echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Ayuda
help:
	@echo "🚀 Comandos disponibles para el proyecto de análisis sentimental:"
	@echo ""
	@echo "Setup:"
	@echo "  make install-dependences - Crea virtual environment e instala dependencias"
	@echo ""
	@echo "Pipeline de Datos:"
	@echo "  make bronze              Ejecuta la ingesta de datos a la zona Bronze. para ver con el detalle del progreso usar SHOW_PROGRESS=true make bronze. Para pararlo usar Ctrl + C"
	@echo "  make silver              Procesa los datos de la zona Bronze a la zona Silver, ejecutando el limpiado de los datos"
	@echo "  make gold                Procesa datos en la zona gold enriqueciendo con ingeniería de características basadas en ontologías"
	@echo ""
	@echo "Modelos Baseline (BSL):"
	@echo "  make bsl-ml-lr           Ejecuta BSL: Logistic Regression"
	@echo "  make bsl-ml-rf           Ejecuta BSL: Random Forest"
	@echo "  make bsl-ml-xgb          Ejecuta BSL: XGBoost"
	@echo "  make bsl-ml-svm          Ejecuta BSL: SVM"
	@echo "  make bsl-dl-bilstm       Ejecuta BSL: BiLSTM"
	@echo "  make bsl-dl-cnn          Ejecuta BSL: CNN1D"
	@echo "  make bsl-dl-mistral      Ejecuta BSL: Mistral"
	@echo "  make bsl-dl-xlmr         Ejecuta BSL: XLM-RoBERTa"
	@echo "  make bsl-rag-llama       Ejecuta BSL: RAG LLaMA3"
	@echo "  make bsl-ml              Ejecuta todos los modelos ML Baseline"
	@echo "  make bsl-dl              Ejecuta todos los modelos DL Baseline"
	@echo "  make run-bsl             Ejecuta TODOS los modelos Baseline ⭐"
	@echo ""
	@echo "Modelos Enriquecidos (ENR):"
	@echo "  make enr-ml-lr           Ejecuta ENR: Logistic Regression"
	@echo "  make enr-ml-rf           Ejecuta ENR: Random Forest"
	@echo "  make enr-ml-xgb          Ejecuta ENR: XGBoost"
	@echo "  make enr-ml-svm          Ejecuta ENR: SVM"
	@echo "  make enr-dl-bilstm       Ejecuta ENR: BiLSTM"
	@echo "  make enr-dl-cnn          Ejecuta ENR: CNN1D"
	@echo "  make enr-dl-mistral      Ejecuta ENR: Mistral"
	@echo "  make enr-dl-xlmr         Ejecuta ENR: XLM-RoBERTa"
	@echo "  make enr-rag-llama       Ejecuta ENR: RAG LLaMA3"
	@echo "  make enr-ml              Ejecuta todos los modelos ML Enriquecidos"
	@echo "  make enr-dl              Ejecuta todos los modelos DL Enriquecidos"
	@echo "  make run-enr             Ejecuta TODOS los modelos Enriquecidos ⭐"
	@echo ""
	@echo "Ejecución Completa:"
	@echo "  make run-all-models      Ejecuta TODOS los modelos (BSL + ENR) 🚀"
	@echo ""
	@echo "Validación y Calidad:"
	@echo "  make validate-nomenclature - Validación completa de nomenclatura ⭐"
	@echo ""
	@echo "Desarrollo:"
	@echo "  make help         - Muestra esta ayuda"
	@echo ""
	@echo "🔧 Variables disponibles:"
	@echo "  SHOW_PROGRESS=true  - Muestra progreso detallado"
	@echo ""
	@echo "📘 Ejemplos:"
	@echo "  make validate-nomenclature      # Validar antes de commit"
	@echo "  SHOW_PROGRESS=true make bronze  # Ingesta con progreso"

clean:
	@echo "🧹 Limpiando archivos generados..."
	rm -rf data/bronze/*.parquet data/silver/*.parquet data/gold/*.parquet data/reports/* models/*.pkl
	@echo "✅ Limpieza completada"

.PHONY: install-dependences bronze silver gold clean help \
        bsl-ml-lr bsl-ml-rf bsl-ml-xgb bsl-ml-svm \
        bsl-dl-bilstm bsl-dl-cnn bsl-dl-mistral bsl-dl-xlmr \
        bsl-rag-llama bsl-ml bsl-dl run-bsl \
        enr-ml-lr enr-ml-rf enr-ml-xgb enr-ml-svm \
        enr-dl-bilstm enr-dl-cnn enr-dl-mistral enr-dl-xlmr \
        enr-rag-llama enr-ml enr-dl run-enr \
        run-all-models
