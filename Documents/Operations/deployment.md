# Guía de Deployment

**Versión:** 1.0  
**Fecha:** 29 de Octubre, 2025

---

## 🖥️ Topología de Deployment Local

```mermaid
graph TB
    subgraph "Máquina Local (macOS)"
        PY[Python 3.12<br/>Virtual Environment]
        MAKE[Makefile<br/>Orchestrator]
        JUP[JupyterLab 4.2.0<br/>Interactive Analysis]
        
        subgraph "Data Storage"
            BRONZE[Bronze Layer<br/>~2 GB Parquet]
            SILVER[Silver Layer<br/>~500 MB Parquet]
            GOLD[Gold Layer<br/>~1 GB Parquet]
        end
        
        subgraph "Artifacts"
            MODELS[ML Models<br/>Joblib files]
            METRICS[Metrics<br/>JSON files]
        end
    end
    
    EXT[Reddit API<br/>External]
    
    PY --> MAKE
    PY --> JUP
    MAKE --> BRONZE
    MAKE --> SILVER
    MAKE --> GOLD
    MAKE --> MODELS
    MAKE --> METRICS
    JUP --> SILVER
    JUP --> GOLD
    MAKE -.->|PRAW| EXT
```

---

## 📋 Requisitos del Sistema

### Hardware Mínimo
- **CPU:** Intel/Apple Silicon (4 cores)
- **RAM:** 8 GB (16 GB recomendado)
- **Disco:** 10 GB libres (SSD recomendado)

### Software
- **OS:** macOS 12+ / Linux / Windows WSL2
- **Python:** 3.12+
- **Git:** 2.40+
- **Make:** GNU Make 3.81+

---

## 🚀 Setup Inicial

### 1. Clonar Repositorio
```bash
git clone https://github.com/feliperosero/analisis_sentimental_reddit.git
cd tesis-analisis-sentimantal-reddit-v2
```

### 2. Crear Virtual Environment
```bash
python3.12 -m venv .venv
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate  # Windows
```

### 3. Instalar Dependencias
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configurar Credenciales Reddit
```bash
cp .env.example .env
# Editar .env con tus credenciales de Reddit API
```

### 5. Validar Setup
```bash
make validate-setup
```

---

## 🔐 Variables de Entorno

**Archivo `.env` (NO commitear):**
```bash
# Reddit API Credentials
REDDIT_CLIENT_ID=your_client_id_here
REDDIT_CLIENT_SECRET=your_client_secret_here
REDDIT_USER_AGENT=reddit_sentiment_analysis/1.0
```

**Obtener credenciales:**
1. Ir a https://www.reddit.com/prefs/apps
2. Crear aplicación tipo "script"
3. Copiar client_id y client_secret

---

## 🏃 Ejecución del Pipeline

### Pipeline Completo
```bash
make all_once  # Ejecuta todas las fases
```

### Comandos Individuales
```bash
make validate-setup    # Validar entorno
make ingest           # Extraer posts de Reddit
make silver           # Limpiar y optimizar
make features         # Enriquecimiento ontológico
make predict          # Entrenar modelos
make metrics          # Generar métricas
make smoke-test       # Tests de humo
```

---

## 📊 Monitoreo

### Logs
- **Ubicación:** `logs/` directory
- **Formato:** `{module}_{timestamp}.log`
- **Nivel:** INFO (configurable en `src/utils/logger.py`)

### Métricas
- **Ubicación:** `artifacts/metrics_*.json`
- **Contenido:** Accuracy, F1, ROC-AUC, confusion matrix

---

## 🔄 CI/CD (Opcional)

### GitHub Actions Template

**Archivo `.github/workflows/ci.yml`:**
```yaml
name: CI Pipeline

on:
  push:
    branches: [ develop, main ]
  pull_request:
    branches: [ develop, main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python 3.12
      uses: actions/setup-python@v4
      with:
        python-version: '3.12'
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
    
    - name: Run validation
      run: make validate-setup
    
    - name: Run smoke tests
      run: make smoke-test
```

---

## 🐳 Docker (Futuro)

**Dockerfile (propuesta):**
```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["make", "all_once"]
```

---

## 🔗 Enlaces Relacionados

- [Environment Setup](../Operations/environment-setup.md)
- [Testing Guide](../Operations/testing-guide.md)
- [Troubleshooting](../Operations/troubleshooting.md)

---

**Última actualización:** 29 de Octubre, 2025
