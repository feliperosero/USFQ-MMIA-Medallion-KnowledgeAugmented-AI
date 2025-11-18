# Guía de Reproducibilidad - FASE 1: Random Forest

**Versión**: 1.0  
**Fecha**: 2025-11-13  
**Objetivo**: Proporcionar instrucciones completas para reproducir los experimentos de FASE 1

---

## 📋 Resumen

Esta guía permite reproducir completamente los experimentos de FASE 1 (Random Forest Baseline vs Enriched) presentados en la tesis, garantizando:

- ✅ Mismos datasets y splits
- ✅ Mismos hiperparámetros
- ✅ Mismos resultados (F1-macro ±0.01)
- ✅ Trazabilidad completa con hashes

**Resultados esperados**:
- BSL F1-macro: 0.318 ± 0.01
- ENR F1-macro: 0.460 ± 0.01
- Mejora: +44.7% ± 2%

---

## 🔧 Requisitos Previos

### Entorno de Desarrollo

```bash
# Sistema operativo
Ubuntu 20.04+ / macOS 12+ / Windows 10+ con WSL2

# Python
Python 3.10 o superior

# Hardware recomendado
- CPU: 4+ cores (Random Forest es paralelizable)
- RAM: 8 GB mínimo, 16 GB recomendado
- Disco: 5 GB libres
- GPU: No requerida para FASE 1
```

### Dependencias de Software

#### Crear entorno virtual

```bash
# Clonar repositorio
git clone https://github.com/feliperosero/analisis_sentimental_reddit.git
cd analisis_sentimental_reddit

# Checkout a branch develop
git checkout develop

# Crear entorno virtual
python3.10 -m venv .venv

# Activar entorno (Linux/macOS)
source .venv/bin/activate

# Activar entorno (Windows)
.venv\Scripts\activate
```

#### Instalar dependencias

```bash
# Instalar paquetes principales
pip install -r requirements.txt

# Verificar instalación
python -c "import sklearn, pandas, numpy, scipy; print('✅ Dependencias instaladas')"
```

#### Dependencias principales

```
# requirements.txt (extracto relevante para FASE 1)
pandas==2.1.4
numpy==1.26.3
scikit-learn==1.3.2
scipy==1.11.4
joblib==1.3.2
pyarrow==14.0.2
tqdm==4.66.1
```

---

## 📁 Estructura de Datos

### Verificar datasets necesarios

```bash
# Verificar estructura de directorios
tree -L 3 data/

# Salida esperada:
# data/
# ├── silver/
# │   └── silver.parquet (35,855 posts, ~15 MB)
# ├── labels/
# │   └── BSL_gold_labels_manual_v02.parquet (1,614 labels, ~50 KB)
# └── gold/
#     └── gold_enriched_ontology.parquet (1,614 posts enriquecidos, ~2 MB)
```

### Validar hashes de datasets

```python
# Ejecutar en Python REPL
import pandas as pd
import hashlib
from pathlib import Path

PROJECT_ROOT = Path.cwd()

# Silver
df_silver = pd.read_parquet(PROJECT_ROOT / "data/silver/silver.parquet")
silver_hash = hashlib.md5(
    pd.util.hash_pandas_object(df_silver).values.tobytes()
).hexdigest()
print(f"Silver hash: {silver_hash}")
# Esperado: b6b373b7bebd7015344603aa4fa710b8

# Labels
df_labels = pd.read_parquet(PROJECT_ROOT / "data/labels/BSL_gold_labels_manual_v02.parquet")
print(f"Labels: {len(df_labels)} registros")
# Esperado: 1,614 registros

# Gold enriched
df_gold = pd.read_parquet(PROJECT_ROOT / "data/gold/gold_enriched_ontology.parquet")
print(f"Gold enriched: {len(df_gold)} registros, {len(df_gold.columns)} columnas")
# Esperado: 1,614 registros, 127 columnas (incluye 37 features ontológicas)
```

**Si los hashes no coinciden**: Los datasets fueron modificados, resultados pueden variar.

---

## 🚀 Ejecución de Experimentos

### Paso 1: Generar Dataset Gold Enriquecido (Opcional)

Si necesitas regenerar `gold_enriched_ontology.parquet`:

```bash
# Ejecutar notebook de enriquecimiento
jupyter nbconvert --to notebook --execute \
    notebooks/ENR_GLD_enrichment_01.ipynb \
    --output ENR_GLD_enrichment_01_executed.ipynb

# Verificar que se generó correctamente
ls -lh data/gold/gold_enriched_ontology.parquet
```

**Tiempo estimado**: 5-10 minutos (depende de CPU)

**Salida esperada**:
- `data/gold/gold_enriched_ontology.parquet` (~2 MB)
- `data/gold/gold_enriched_ontology_metadata.json` (~2 KB)

### Paso 2: Entrenar Modelo Baseline (BSL)

```bash
# Ejecutar notebook BSL
jupyter nbconvert --to notebook --execute \
    notebooks/BSL_ML_gld_tfidf_rf_02.ipynb \
    --output BSL_ML_gld_tfidf_rf_02_executed.ipynb
```

**Tiempo estimado**: 2-3 minutos

**Salida esperada**:
```
artifacts/BSL/
├── BSL_model_gld_tfidf_rf_02.joblib       (~50 MB)
├── BSL_vec_gld_tfidf_rf_02.joblib         (~5 MB)
└── BSL_metric_gld_tfidf_rf_02.json        (~1 KB)
```

**Verificar resultados**:

```python
import json

with open("artifacts/BSL/BSL_metric_gld_tfidf_rf_02.json") as f:
    bsl_metrics = json.load(f)

print(f"F1-macro: {bsl_metrics['f1_macro']:.4f}")
# Esperado: ~0.3180 (±0.01)
```

### Paso 3: Entrenar Modelo Enriched (ENR)

```bash
# Ejecutar notebook ENR
jupyter nbconvert --to notebook --execute \
    notebooks/ENR_ML_gld_tfidf_rf_02.ipynb \
    --output ENR_ML_gld_tfidf_rf_02_executed.ipynb
```

**Tiempo estimado**: 2-3 minutos

**Salida esperada**:
```
artifacts/ENR/
├── ENR_model_gld_tfidf_rf_02.joblib       (~50 MB)
├── ENR_vec_gld_tfidf_rf_02.joblib         (~5 MB)
└── ENR_metric_gld_tfidf_rf_02.json        (~2 KB)
```

**Verificar resultados**:

```python
import json

with open("artifacts/ENR/ENR_metric_gld_tfidf_rf_02.json") as f:
    enr_metrics = json.load(f)

print(f"F1-macro: {enr_metrics['f1_macro']:.4f}")
# Esperado: ~0.4600 (±0.01)
```

### Paso 4: Comparar Resultados

```python
import json

# Cargar métricas
with open("artifacts/BSL/BSL_metric_gld_tfidf_rf_02.json") as f:
    bsl = json.load(f)

with open("artifacts/ENR/ENR_metric_gld_tfidf_rf_02.json") as f:
    enr = json.load(f)

# Calcular mejora
delta = enr['f1_macro'] - bsl['f1_macro']
delta_pct = 100 * delta / bsl['f1_macro']

print("=" * 60)
print("COMPARACIÓN BSL vs ENR")
print("=" * 60)
print(f"Baseline (BSL):  {bsl['f1_macro']:.4f}")
print(f"Enriched (ENR):  {enr['f1_macro']:.4f}")
print(f"Delta absoluto:  {delta:+.4f}")
print(f"Delta relativo:  {delta_pct:+.2f}%")
print("=" * 60)

# Esperado:
# Baseline (BSL):  0.3180
# Enriched (ENR):  0.4600
# Delta absoluto:  +0.1420
# Delta relativo:  +44.68%
```

---

## 🔍 Validación de Resultados

### Verificar Splits Consistentes

Los splits deben ser idénticos entre BSL y ENR:

```python
import joblib

# Cargar splits compartidos
splits = joblib.load("artifacts/GEN/splits/GEN_split_gld_reddit_indices_v01.joblib")

print("Splits:")
print(f"  Train: {len(splits['train'])} registros")
print(f"  Val:   {len(splits['val'])} registros")
print(f"  Test:  {len(splits['test'])} registros")

# Verificar metadata
print(f"\nMetadata:")
print(f"  Seed: {splits.get('seed', 'N/A')}")
print(f"  Created: {splits.get('created_at', 'N/A')}")

# Verificar no hay overlaps
train_set = set(splits['train'])
val_set = set(splits['val'])
test_set = set(splits['test'])

overlaps = (
    (train_set & val_set) or 
    (train_set & test_set) or 
    (val_set & test_set)
)

if overlaps:
    print("\n⚠️  WARNING: Overlaps entre splits detectados!")
else:
    print("\n✅ Sin overlaps entre splits")
```

**Salida esperada**:
```
Splits:
  Train: 968 registros
  Val:   323 registros
  Test:  323 registros

Metadata:
  Seed: 42
  Created: 2024-11-XX

✅ Sin overlaps entre splits
```

### Verificar Hiperparámetros

```python
import joblib

# Cargar modelos
bsl_model = joblib.load("artifacts/BSL/BSL_model_gld_tfidf_rf_02.joblib")
enr_model = joblib.load("artifacts/ENR/ENR_model_gld_tfidf_rf_02.joblib")

print("Hiperparámetros BSL:")
print(f"  n_estimators:     {bsl_model.n_estimators}")
print(f"  max_depth:        {bsl_model.max_depth}")
print(f"  min_samples_leaf: {bsl_model.min_samples_leaf}")
print(f"  class_weight:     {bsl_model.class_weight}")
print(f"  random_state:     {bsl_model.random_state}")

print("\nHiperparámetros ENR:")
print(f"  n_estimators:     {enr_model.n_estimators}")
print(f"  max_depth:        {enr_model.max_depth}")
print(f"  min_samples_leaf: {enr_model.min_samples_leaf}")
print(f"  class_weight:     {enr_model.class_weight}")
print(f"  random_state:     {enr_model.random_state}")
```

**Valores esperados (ambos modelos)**:
```
n_estimators:     300
max_depth:        20
min_samples_leaf: 2
class_weight:     balanced
random_state:     42
```

### Verificar Features Ontológicas

```python
import pandas as pd

# Cargar dataset enriquecido
df_gold = pd.read_parquet("data/gold/gold_enriched_ontology.parquet")

# Features ontológicas
ont_cols = [col for col in df_gold.columns if col.startswith('ont_')]

print(f"Total features ontológicas: {len(ont_cols)}")
# Esperado: 37

print(f"\nTop 10 features ontológicas:")
for i, col in enumerate(ont_cols[:10], 1):
    print(f"  {i:2d}. {col}")

# Verificar cobertura
posts_with_ont = (df_gold[ont_cols].abs().sum(axis=1) > 0).sum()
coverage = 100 * posts_with_ont / len(df_gold)

print(f"\nCobertura ontológica: {coverage:.2f}%")
# Esperado: ~92.26%
```

---

## 🐛 Troubleshooting

### Problema 1: Datasets no encontrados

**Error**:
```
FileNotFoundError: [Errno 2] No such file or directory: 'data/silver/silver.parquet'
```

**Solución**:
1. Verificar que estás en el directorio raíz del proyecto
2. Ejecutar `pwd` (Linux/macOS) o `cd` (Windows) para confirmar
3. Verificar estructura con `ls -la data/`
4. Si faltan archivos, descargarlos del repositorio o regenerarlos

### Problema 2: Hashes no coinciden

**Error**: Hash MD5 de silver.parquet diferente al esperado

**Causas posibles**:
- Dataset fue modificado/regenerado
- Versión diferente de pandas (puede afectar serialización)

**Solución**:
```python
# Verificar versión de pandas
import pandas as pd
print(pd.__version__)
# Recomendado: 2.1.4

# Si hash sigue sin coincidir, aceptar el nuevo hash pero documentar
# Los resultados pueden variar ligeramente
```

### Problema 3: OOM (Out of Memory)

**Error**: `MemoryError` durante entrenamiento

**Causas**:
- RAM insuficiente (< 8 GB)
- Muchos procesos en paralelo

**Solución**:
```python
# Editar notebooks, reducir n_jobs
model = RandomForestClassifier(
    n_estimators=300,
    max_depth=20,
    min_samples_leaf=2,
    class_weight='balanced',
    random_state=42,
    n_jobs=4,  # Cambiar de -1 a 4 (o 2)
    verbose=1
)
```

### Problema 4: Resultados diferentes

**Error**: F1-macro difiere más de ±0.02

**Causas posibles**:
1. Seed no fijado correctamente
2. Versión diferente de scikit-learn
3. Dataset modificado

**Diagnóstico**:
```python
import sklearn
import numpy as np

print(f"scikit-learn: {sklearn.__version__}")  # Esperado: 1.3.2
print(f"NumPy: {np.__version__}")              # Esperado: 1.26.3

# Verificar seed
np.random.seed(42)
sample = np.random.randint(0, 100, 10)
print(sample)
# Esperado: [51 92 14 71 60 20 82 86 74 74]
```

**Solución**: Actualizar a versiones recomendadas o aceptar ligera variación.

### Problema 5: Notebook no ejecuta

**Error**: Jupyter no encuentra kernel

**Solución**:
```bash
# Instalar ipykernel en el entorno virtual
pip install ipykernel

# Crear kernel para Jupyter
python -m ipykernel install --user --name=tesis_env --display-name="Python (Tesis)"

# Verificar kernels disponibles
jupyter kernelspec list

# En Jupyter, seleccionar kernel "Python (Tesis)"
```

---

## 📊 Validación Estadística

### Test de Reproducibilidad

Ejecutar experimento 5 veces y verificar estabilidad:

```python
import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score

# Cargar datos (asumiendo ya están cargados)
# X_train_tfidf, y_train, X_test_tfidf, y_test

results = []

for seed in [42, 123, 456, 789, 1011]:
    model = RandomForestClassifier(
        n_estimators=300,
        max_depth=20,
        min_samples_leaf=2,
        class_weight='balanced',
        random_state=seed,
        n_jobs=-1
    )
    
    model.fit(X_train_tfidf, y_train)
    y_pred = model.predict(X_test_tfidf)
    f1 = f1_score(y_test, y_pred, average='macro')
    results.append(f1)
    print(f"Seed {seed}: F1-macro = {f1:.4f}")

print(f"\nEstadísticas:")
print(f"  Media:    {np.mean(results):.4f}")
print(f"  Std:      {np.std(results):.4f}")
print(f"  Min:      {np.min(results):.4f}")
print(f"  Max:      {np.max(results):.4f}")
print(f"  Rango:    {np.max(results) - np.min(results):.4f}")

# Esperado para BSL:
# Media:    ~0.318
# Std:      <0.005
# Rango:    <0.01
```

**Interpretación**:
- Std < 0.005: Modelo estable
- Std > 0.01: Alta varianza, revisar datos/splits

---

## 📝 Checklist de Reproducibilidad

Antes de reportar resultados, verificar:

- [ ] **Entorno**
  - [ ] Python 3.10+
  - [ ] Dependencias instaladas (requirements.txt)
  - [ ] Versiones correctas de sklearn, pandas, numpy

- [ ] **Datos**
  - [ ] silver.parquet existe y hash coincide
  - [ ] BSL_gold_labels_manual_v02.parquet existe (1,614 registros)
  - [ ] gold_enriched_ontology.parquet existe (1,614 registros, 127 columnas)
  - [ ] Splits compartidos existen y sin overlaps

- [ ] **Modelos**
  - [ ] Hiperparámetros correctos (n_estimators=300, max_depth=20, etc.)
  - [ ] Seed fijado a 42
  - [ ] TF-IDF con 10,000 features, ngrams (1,2)
  - [ ] Features ontológicas: 37 (v05)

- [ ] **Resultados**
  - [ ] BSL F1-macro: 0.318 ± 0.01
  - [ ] ENR F1-macro: 0.460 ± 0.01
  - [ ] Mejora: +44.7% ± 2%
  - [ ] Artifacts guardados en artifacts/BSL/ y artifacts/ENR/

- [ ] **Validación**
  - [ ] Splits idénticos entre BSL y ENR
  - [ ] Sin overlaps entre train/val/test
  - [ ] Cobertura ontológica ~92%
  - [ ] Classification report detallado guardado

---

## 🔄 Flujo Completo de Reproducción

### Script Automatizado

Crear `scripts/reproduce_fase1.sh`:

```bash
#!/bin/bash
set -e  # Exit on error

echo "================================================"
echo "REPRODUCCIÓN FASE 1: Random Forest BSL vs ENR"
echo "================================================"

# 1. Activar entorno
echo -e "\n[1/6] Activando entorno virtual..."
source .venv/bin/activate

# 2. Verificar dependencias
echo -e "\n[2/6] Verificando dependencias..."
python -c "import sklearn, pandas, numpy; print('✅ Dependencias OK')"

# 3. Verificar datasets
echo -e "\n[3/6] Verificando datasets..."
python -c "
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path.cwd()
assert (PROJECT_ROOT / 'data/silver/silver.parquet').exists(), 'Silver no encontrado'
assert (PROJECT_ROOT / 'data/labels/BSL_gold_labels_manual_v02.parquet').exists(), 'Labels no encontrado'
assert (PROJECT_ROOT / 'data/gold/gold_enriched_ontology.parquet').exists(), 'Gold enriched no encontrado'
print('✅ Datasets OK')
"

# 4. Ejecutar BSL
echo -e "\n[4/6] Entrenando modelo BSL..."
jupyter nbconvert --to notebook --execute \
    notebooks/BSL_ML_gld_tfidf_rf_02.ipynb \
    --output BSL_ML_gld_tfidf_rf_02_executed.ipynb \
    --ExecutePreprocessor.timeout=600

# 5. Ejecutar ENR
echo -e "\n[5/6] Entrenando modelo ENR..."
jupyter nbconvert --to notebook --execute \
    notebooks/ENR_ML_gld_tfidf_rf_02.ipynb \
    --output ENR_ML_gld_tfidf_rf_02_executed.ipynb \
    --ExecutePreprocessor.timeout=600

# 6. Comparar resultados
echo -e "\n[6/6] Comparando resultados..."
python -c "
import json

with open('artifacts/BSL/BSL_metric_gld_tfidf_rf_02.json') as f:
    bsl = json.load(f)

with open('artifacts/ENR/ENR_metric_gld_tfidf_rf_02.json') as f:
    enr = json.load(f)

delta = enr['f1_macro'] - bsl['f1_macro']
delta_pct = 100 * delta / bsl['f1_macro']

print('=' * 60)
print('RESULTADOS FINALES')
print('=' * 60)
print(f'BSL F1-macro:    {bsl[\"f1_macro\"]:.4f}')
print(f'ENR F1-macro:    {enr[\"f1_macro\"]:.4f}')
print(f'Delta absoluto:  {delta:+.4f}')
print(f'Delta relativo:  {delta_pct:+.2f}%')
print('=' * 60)

# Validar que está dentro de rangos esperados
assert 0.31 <= bsl['f1_macro'] <= 0.33, f'BSL fuera de rango: {bsl[\"f1_macro\"]}'
assert 0.45 <= enr['f1_macro'] <= 0.47, f'ENR fuera de rango: {enr[\"f1_macro\"]}'
assert delta_pct >= 40, f'Mejora muy baja: {delta_pct}%'

print('\\n✅ REPRODUCCIÓN EXITOSA')
"

echo -e "\n================================================"
echo "REPRODUCCIÓN COMPLETADA"
echo "================================================"
```

**Ejecutar**:
```bash
chmod +x scripts/reproduce_fase1.sh
./scripts/reproduce_fase1.sh
```

**Tiempo total estimado**: 10-15 minutos

---

## 📚 Referencias

### Notebooks
- `notebooks/BSL_ML_gld_tfidf_rf_02.ipynb` - Modelo Baseline
- `notebooks/ENR_ML_gld_tfidf_rf_02.ipynb` - Modelo Enriched
- `notebooks/ENR_GLD_enrichment_01.ipynb` - Generación de features ontológicas

### Documentación
- `Documents/Analysis/FASE1_RandomForest_Baseline_Enriched.md` - Análisis completo
- `Documents/Analysis/Analisis_Features_Ontologicas_v05.md` - Features técnicas
- `Documents/Operations/GUIA_USO_DATASET_GOLD_v05.md` - Guía de datasets

### Código Fuente
- `src/ontology/enricher.py` - OntologyEnricher
- `src/utils/artifact_paths.py` - Gestión de artifacts

### Datasets
- `data/silver/silver.parquet` - 35,855 posts sin etiquetar
- `data/labels/BSL_gold_labels_manual_v02.parquet` - 1,614 labels manuales
- `data/gold/gold_enriched_ontology.parquet` - 1,614 posts + 37 features ontológicas

---

## 💬 Soporte

Si encuentras problemas durante la reproducción:

1. **Revisar esta guía** - La mayoría de problemas están documentados en Troubleshooting
2. **Verificar checklist** - Asegurar que todos los pasos están completos
3. **Revisar logs** - Los notebooks ejecutados (.ipynb) contienen logs detallados
4. **Comparar con baseline** - Usar script automatizado para validar

**Para reportar un problema**:
- Versión de Python (`python --version`)
- Versiones de paquetes (`pip freeze`)
- Hash de datasets
- Mensaje de error completo
- Salida esperada vs observada

---

**Documento generado**: 2025-11-13  
**Versión**: 1.0  
**Última actualización**: 2025-11-13  
**Mantenido por**: Sistema de análisis automatizado
