# 🛡️ Guía de Validación de Nomenclatura

Esta guía explica cómo usar el sistema de validación automática de nomenclatura para notebooks y artifacts.

---

## 📋 Tabla de Contenidos

- [¿Qué valida el sistema?](#qué-valida-el-sistema)
- [Instalación](#instalación)
- [Uso Básico](#uso-básico)
- [Comandos Make](#comandos-make)
- [Pre-commit Hooks](#pre-commit-hooks)
- [Validación en CI/CD](#validación-en-cicd)
- [Solución de Problemas](#solución-de-problemas)

---

## 🎯 ¿Qué valida el sistema?

El sistema valida que **todos** los notebooks y artifacts sigan el estándar de nomenclatura del proyecto:

### ✅ Notebooks
```
Formato: {ENFOQUE}_{TIPO}_{LAYER}_{MODELO}_{SEQ}.ipynb

Válidos:
✅ BSL_ML_gld_tfidf_lr_01.ipynb
✅ ENR_VIZ_gld_ontology_01.ipynb
✅ CMP_EDA_slv_temporal_01.ipynb

Inválidos:
❌ baseline_model.ipynb                  # No sigue formato
❌ BSL_ML_tfidf_lr_01.ipynb             # Falta LAYER
❌ BSL_INVALID_gld_test_01.ipynb        # TIPO inválido
```

### ✅ Artifacts
```
Formato: {ENFOQUE}_{CATEGORIA}_{LAYER}_{NOMBRE}_{VERSION}.{EXT}

Válidos:
✅ BSL_model_gld_tfidf_lr_v01.joblib
✅ ENR_metric_gld_performance_v01.json
✅ GEN_config_gld_label_map_v01.json

Inválidos:
❌ tfidf_vectorizer.joblib              # Nombre legacy
❌ BSL_model_tfidf_lr_v01.joblib       # Falta LAYER
❌ BSL_model_gld_tfidf_lr.joblib       # Falta VERSION
```

### 🚫 Archivos Legacy Bloqueados
El sistema **rechaza** automáticamente archivos con nombres antiguos:
- `tfidf_vectorizer.joblib`
- `logreg_tfidf_baseline.joblib`
- `logistic_regression_baseline.joblib`
- `model_info.json`
- `metrics_baseline.json`
- `*_enriched.joblib`
- `*_baseline.json`

---

## 🚀 Instalación

### 1. Instalar dependencias

```bash
# Instalar herramientas de validación
pip install -r requirements.txt

# O solo las herramientas de validación
pip install pre-commit black flake8 isort nbqa
```

### 2. Instalar pre-commit hooks

```bash
# Opción 1: Usar Make (recomendado)
make install-hooks

# Opción 2: Manual
pre-commit install
```

Esto instalará hooks que se ejecutan **automáticamente antes de cada commit**.

---

## 💻 Uso Básico

### Validar manualmente un archivo

```bash
# Validar un notebook
python -m src.quality.validate_nomenclature --type notebooks \
    notebooks/BSL_ML_gld_tfidf_lr_01.ipynb

# Validar un artifact
python -m src.quality.validate_nomenclature --type artifacts \
    artifacts/BSL_model_gld_tfidf_lr_v01.joblib

# Verificar archivos legacy
python -m src.quality.validate_nomenclature --type legacy \
    artifacts/tfidf_vectorizer.joblib
```

### Validar múltiples archivos

```bash
# Validar todos los notebooks
python -m src.quality.validate_nomenclature --type notebooks \
    notebooks/*.ipynb

# Validar todos los artifacts
python -m src.quality.validate_nomenclature --type artifacts \
    artifacts/**/*.joblib artifacts/**/*.json
```

---

## 🔧 Comandos Make

El proyecto incluye comandos `make` para facilitar la validación:

### Validación Individual

```bash
# Validar solo notebooks
make validate-notebooks

# Validar solo artifacts
make validate-artifacts

# Verificar archivos legacy
make validate-no-legacy
```

### Validación Completa

```bash
# Ejecutar TODAS las validaciones de nomenclatura
make validate-nomenclature
```

Esto ejecuta:
1. ✅ Validación de notebooks
2. ✅ Validación de artifacts
3. ✅ Verificación de nombres legacy

### Linting Completo

```bash
# Ejecutar todos los linters (nomenclatura + código)
make lint-all
```

---

## 🪝 Pre-commit Hooks

Una vez instalados, los hooks se ejecutan **automáticamente** antes de cada commit.

### Funcionamiento

```bash
# 1. Hacer cambios en archivos
vim notebooks/BSL_ML_gld_new_model_01.ipynb

# 2. Agregar al staging
git add notebooks/BSL_ML_gld_new_model_01.ipynb

# 3. Intentar commit
git commit -m "feat: add new baseline model"

# 4. Los hooks se ejecutan automáticamente:
# ✅ Validar nomenclatura de notebooks...
# ✅ Validar nomenclatura de artifacts...
# ✅ Bloquear nombres legacy...
# ✅ Formatear código con Black...
# ✅ Verificar imports con isort...
```

### Si la validación falla

```bash
# Si un archivo no cumple el estándar:
❌ Notebook inválido: notebooks/baseline_model.ipynb
   Razón: Formato incorrecto. Esperado: ENFOQUE_TIPO_LAYER_MODELO_SEQ.ipynb
   ✅ Ejemplo correcto: BSL_ML_gld_tfidf_lr_01.ipynb

# El commit se BLOQUEA hasta corregir el archivo
```

### Saltar validación (NO RECOMENDADO)

```bash
# Solo en casos excepcionales
git commit --no-verify -m "WIP: trabajo en progreso"
```

### Ejecutar hooks manualmente

```bash
# Ejecutar sin hacer commit
pre-commit run --all-files

# Ejecutar solo validación de nomenclatura
pre-commit run validate-notebook-nomenclature --all-files
pre-commit run validate-artifact-nomenclature --all-files
```

---

## 🤖 Validación en CI/CD

### GitHub Actions

El repositorio incluye un workflow de GitHub Actions (`.github/workflows/validate-nomenclature.yml`) que valida automáticamente en:

- ✅ Pull Requests
- ✅ Push a `main` o `develop`

**Proceso:**
1. Detecta archivos modificados (notebooks, artifacts)
2. Valida nomenclatura
3. Bloquea merge si hay errores

**Ver resultados:**
- GitHub → Pull Request → "Checks" tab
- Buscar: "Validar estándar de nomenclatura"

### Logs de validación

```yaml
🔍 Validando notebooks modificados...
✅ notebooks/BSL_ML_gld_tfidf_lr_01.ipynb cumple el estándar

🔍 Validando artifacts modificados...
✅ artifacts/BSL_model_gld_tfidf_lr_v01.joblib cumple el estándar

✅ VALIDACIÓN COMPLETA EXITOSA
```

---

## 🔍 Solución de Problemas

### Error: "ENFOQUE 'XYZ' inválido"

```bash
❌ Notebook inválido: notebooks/XYZ_ML_gld_test_01.ipynb
   Razón: ENFOQUE 'XYZ' inválido. Debe ser uno de: {'BSL', 'ENR', 'CMP', 'GEN', 'SUM', 'EXP'}
```

**Solución:** Renombrar usando un prefijo válido:
```bash
# Renombrar archivo
mv notebooks/XYZ_ML_gld_test_01.ipynb notebooks/EXP_ML_gld_test_01.ipynb

# Usar EXP para experimental, BSL para baseline, ENR para enriched
```

### Error: "LAYER 'xyz' inválido"

```bash
❌ Artifact inválido: artifacts/BSL_model_xyz_tfidf_v01.joblib
   Razón: LAYER 'xyz' inválido. Debe ser uno de: {'slv', 'gld', 'brz'}
```

**Solución:** Usar layer válido:
- `slv` (silver) - Datos intermedios
- `gld` (gold) - Datos finales
- `brz` (bronze) - Datos crudos

```bash
mv artifacts/BSL_model_xyz_tfidf_v01.joblib \
   artifacts/BSL_model_gld_tfidf_v01.joblib
```

### Error: "VERSION faltante"

```bash
❌ Artifact inválido: artifacts/BSL_model_gld_tfidf.joblib
   Razón: Formato general incorrecto o VERSION faltante (debe ser v01, v02, etc.)
```

**Solución:** Agregar versión:
```bash
mv artifacts/BSL_model_gld_tfidf.joblib \
   artifacts/BSL_model_gld_tfidf_v01.joblib
```

### Error: "Usa nomenclatura legacy"

```bash
❌ Artifact inválido: artifacts/tfidf_vectorizer.joblib
   Razón: Usa nomenclatura legacy (antigua). Debe seguir el estándar actual.
```

**Solución:** Renombrar según estándar:
```bash
mv artifacts/tfidf_vectorizer.joblib \
   artifacts/BSL_vec_gld_tfidf_v01.joblib
```

### Pre-commit no se ejecuta

```bash
# Verificar instalación
pre-commit --version

# Reinstalar hooks
pre-commit uninstall
pre-commit install

# Verificar configuración
pre-commit run --all-files
```

### Desactivar temporalmente un hook

```bash
# Editar .pre-commit-config.yaml
# Comentar el hook:
# hooks:
#   - id: validate-notebook-nomenclature
#     ...

# Actualizar hooks
pre-commit install
```

---

## 📖 Referencias

- **Estándar completo:** `README.md#nomenclatura-de-artifacts`
- **Implementación:** `src/utils/artifact_paths.py`
- **Script de validación:** `src/quality/validate_nomenclature.py`
- **Configuración pre-commit:** `.pre-commit-config.yaml`
- **GitHub Actions:** `.github/workflows/validate-nomenclature.yml`

---

## 💡 Tips y Mejores Prácticas

### ✅ Buenas prácticas

1. **Instalar hooks al inicio del proyecto:**
   ```bash
   make install-hooks  # Solo una vez
   ```

2. **Validar antes de commit manual:**
   ```bash
   make validate-nomenclature
   ```

3. **Usar comandos make para consistencia:**
   ```bash
   make validate-notebooks  # Solo notebooks
   make lint-all           # Todo el proyecto
   ```

4. **Revisar logs de validación en CI:**
   - Siempre antes de hacer merge
   - Corregir errores inmediatamente

### ❌ Evitar

1. ❌ No usar `--no-verify` a menos que sea absolutamente necesario
2. ❌ No renombrar manualmente sin validar después
3. ❌ No commitear archivos legacy (el hook los bloqueará)
4. ❌ No ignorar errores de validación en CI

---

## 🎯 Resumen de Comandos

```bash
# Instalación (una vez)
make install-hooks

# Validación manual (antes de commit)
make validate-nomenclature

# Validación específica
make validate-notebooks
make validate-artifacts
make validate-no-legacy

# Linting completo
make lint-all

# Ejecutar hooks sin commit
pre-commit run --all-files

# Validar archivo individual
python -m src.quality.validate_nomenclature --type notebooks file.ipynb
python -m src.quality.validate_nomenclature --type artifacts file.joblib
```

---

**Última actualización:** 3 de Noviembre, 2025
**Versión:** 1.0.0
**Mantenedor:** @feliperosero
