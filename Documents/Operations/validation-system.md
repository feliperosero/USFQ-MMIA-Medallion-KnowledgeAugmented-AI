# 🛡️ Sistema de Validación de Nomenclatura

**Versión:** 1.0.0
**Fecha:** 4 de Noviembre, 2025
**Estado:** ✅ ACTIVO EN PRODUCCIÓN

---

## 📋 Tabla de Contenidos

1. [Descripción General](#descripción-general)
2. [Instalación](#instalación)
3. [Uso Diario](#uso-diario)
4. [Comandos Disponibles](#comandos-disponibles)
5. [Pre-commit Hooks](#pre-commit-hooks)
6. [Validación en CI/CD](#validación-en-cicd)
7. [Solución de Problemas](#solución-de-problemas)
8. [Estándares de Nomenclatura](#estándares-de-nomenclatura)

---

## 🎯 Descripción General

El **Sistema de Validación de Nomenclatura** es un conjunto de herramientas automáticas que garantizan que todos los notebooks y artifacts del proyecto sigan un estándar de nomenclatura consistente.

### **¿Qué Valida?**

✅ **Notebooks:** `{ENFOQUE}_{TIPO}_{LAYER}_{MODELO}_{SEQ}.ipynb`
- Ejemplo: `BSL_ML_gld_tfidf_lr_01.ipynb`

✅ **Artifacts:** `{ENFOQUE}_{CATEGORIA}_{LAYER}_{NOMBRE}_{VERSION}.{EXT}`
- Ejemplo: `BSL_model_gld_tfidf_lr_v01.joblib`

❌ **Bloquea:** Nombres legacy (antiguos) como `tfidf_vectorizer.joblib`

### **Componentes del Sistema**

1. **Pre-commit Hooks** (`.pre-commit-config.yaml`)
   - Se ejecutan automáticamente antes de cada commit
   - Bloquean commits con archivos mal nombrados
   - Formatean código automáticamente

2. **Script de Validación** (`src/quality/validate_nomenclature.py`)
   - Validación programática con mensajes detallados
   - Puede ejecutarse manualmente
   - Retorna códigos de error para CI/CD

3. **GitHub Actions** (`.github/workflows/validate-nomenclature.yml`)
   - Validación automática en Pull Requests
   - Previene merge de código no conforme
   - Ejecuta en cada push a main/develop

4. **Comandos Make** (`Makefile`)
   - `make validate-nomenclature` - Validación completa
   - `make install-hooks` - Instalación de hooks
   - `make lint-all` - Linting completo

---

## 🚀 Instalación

### **Paso 1: Instalar Dependencias**

```bash
# Activar entorno virtual
source .venv/bin/activate

# Instalar herramientas de validación
pip install -r requirements.txt
```

**Dependencias instaladas:**
- `pre-commit>=3.6.0` - Framework de hooks
- `black>=24.3.0` - Formateo de código
- `flake8>=7.0.0` - Linting
- `isort>=5.13.0` - Ordenamiento de imports
- `nbqa>=1.8.0` - Herramientas para notebooks

### **Paso 2: Instalar Pre-commit Hooks**

```bash
# Opción A: Usar Make (recomendado)
make install-hooks

# Opción B: Comando directo
pre-commit install
```

**Salida esperada:**
```
🔧 Instalando pre-commit hooks...
pre-commit installed at .git/hooks/pre-commit
✅ Pre-commit hooks instalados
💡 Los commits ahora validarán automáticamente la nomenclatura
```

### **Paso 3: Verificar Instalación**

```bash
# Ejecutar hooks manualmente
pre-commit run --all-files
```

Si todo está bien, verás:
```
Validar nomenclatura de notebooks.......................Passed ✅
Validar nomenclatura de artifacts.......................Passed ✅
trim trailing whitespace................................Passed ✅
black...................................................Passed ✅
flake8..................................................Passed ✅
isort...................................................Passed ✅
```

---

## 💻 Uso Diario

### **Flujo de Trabajo Normal**

#### **1. Crear o Modificar Archivos**

```bash
# Crear notebook con nombre correcto
touch notebooks/BSL_ML_gld_new_model_01.ipynb

# Modificar código Python
vim src/quality/my_module.py
```

#### **2. Validar Antes de Commit (Opcional)**

```bash
# Validar nomenclatura manualmente
make validate-nomenclature

# O validar archivo específico
python -m src.quality.validate_nomenclature --type notebooks \
    notebooks/BSL_ML_gld_new_model_01.ipynb
```

#### **3. Hacer Commit**

```bash
git add notebooks/BSL_ML_gld_new_model_01.ipynb
git commit -m "feat: add new baseline model"
```

**Los hooks se ejecutan automáticamente:**
```
Validar nomenclatura de notebooks.......................Passed ✅
Validar nomenclatura de artifacts.......................Skipped ⏭️
Bloquear nombres legacy.................................Skipped ⏭️
trim trailing whitespace................................Passed ✅
black...................................................Passed ✅
flake8..................................................Passed ✅
isort...................................................Passed ✅

✅ Commit exitoso
```

#### **4. Push a GitHub**

```bash
git push origin develop
```

GitHub Actions ejecutará las validaciones automáticamente.

---

### **Escenarios Comunes**

#### **✅ Escenario 1: Archivo Correcto**

```bash
# Notebook con nombre correcto
git add notebooks/BSL_ML_gld_tfidf_lr_01.ipynb
git commit -m "feat: add baseline model"

# ✅ Hooks pasan
# ✅ Commit exitoso
# ✅ Push exitoso
```

#### **❌ Escenario 2: Archivo Incorrecto**

```bash
# Notebook con nombre incorrecto
touch notebooks/baseline_model.ipynb
git add notebooks/baseline_model.ipynb
git commit -m "add model"

# 🔍 Hooks ejecutan...
# ❌ Validar nomenclatura de notebooks...........Failed
#
# ❌ Notebook inválido: baseline_model.ipynb
#    Razón: Formato incorrecto. Esperado: ENFOQUE_TIPO_LAYER_MODELO_SEQ.ipynb
#    ✅ Ejemplo correcto: BSL_ML_gld_tfidf_lr_01.ipynb
#
# ❌ COMMIT BLOQUEADO
```

**Solución:**
```bash
# Renombrar archivo
mv notebooks/baseline_model.ipynb notebooks/BSL_ML_gld_baseline_01.ipynb

# Volver a intentar
git add notebooks/BSL_ML_gld_baseline_01.ipynb
git commit -m "feat: add baseline model"
# ✅ Ahora funciona
```

#### **🚫 Escenario 3: Nombre Legacy**

```bash
# Artifact con nombre legacy
touch artifacts/tfidf_vectorizer.joblib
git add artifacts/tfidf_vectorizer.joblib
git commit -m "add vectorizer"

# ❌ Bloquear nombres legacy...........Failed
#
# ❌ Artifact inválido: tfidf_vectorizer.joblib
#    Razón: Usa nomenclatura legacy (antigua). Debe seguir el estándar actual.
#    ✅ Debe usar: BSL_vec_gld_tfidf_v01.joblib
#
# ❌ COMMIT BLOQUEADO
```

---

## 🔧 Comandos Disponibles

### **Comandos Make**

#### **Validación**

```bash
# Validación completa (notebooks + artifacts + legacy)
make validate-nomenclature

# Validar solo notebooks
make validate-notebooks

# Validar solo artifacts
make validate-artifacts

# Verificar nombres legacy
make validate-no-legacy

# Ejecutar todos los linters
make lint-all
```

#### **Hooks**

```bash
# Instalar pre-commit hooks
make install-hooks
```

### **Comandos Pre-commit**

```bash
# Ejecutar todos los hooks manualmente (sin commit)
pre-commit run --all-files

# Ejecutar hook específico
pre-commit run validate-notebook-nomenclature
pre-commit run validate-artifact-nomenclature
pre-commit run black
pre-commit run flake8

# Ver hooks instalados
pre-commit run --all-files --verbose

# Actualizar versiones de hooks
pre-commit autoupdate

# Desinstalar hooks (NO RECOMENDADO)
pre-commit uninstall
```

### **Comandos Python Directo**

```bash
# Validar notebook
python -m src.quality.validate_nomenclature --type notebooks \
    notebooks/BSL_ML_gld_tfidf_lr_01.ipynb

# Validar artifact
python -m src.quality.validate_nomenclature --type artifacts \
    artifacts/BSL_model_gld_tfidf_lr_v01.joblib

# Verificar nombre legacy
python -m src.quality.validate_nomenclature --type legacy \
    artifacts/tfidf_vectorizer.joblib

# Validar múltiples archivos
python -m src.quality.validate_nomenclature --type notebooks \
    notebooks/*.ipynb
```

---

## 🪝 Pre-commit Hooks

### **Hooks Activos**

#### **1. Hooks Personalizados (Nomenclatura)**

| Hook | Descripción | Archivos |
|------|-------------|----------|
| `validate-notebook-nomenclature` | Valida nombres de notebooks | `notebooks/**/*.ipynb` |
| `validate-artifact-nomenclature` | Valida nombres de artifacts | `artifacts/**/*.{joblib,json,npy,csv,pt,png,pkl}` |
| `block-legacy-artifacts` | Bloquea nombres legacy | `artifacts/**/*.{joblib,json,npy}` |

#### **2. Hooks Estándar (Python)**

| Hook | Descripción | Qué Hace |
|------|-------------|----------|
| `trailing-whitespace` | Elimina espacios al final | Limpia automáticamente |
| `end-of-file-fixer` | Agrega newline al final | Agrega si falta |
| `check-yaml` | Valida archivos YAML | Verifica sintaxis |
| `check-json` | Valida archivos JSON | Verifica sintaxis |
| `check-merge-conflict` | Detecta conflictos de merge | Previene commits |
| `detect-private-key` | Detecta claves privadas | Previene leaks |
| `black` | Formatea código Python | Formatea automáticamente |
| `flake8` | Lint de código Python | Reporta errores |
| `isort` | Ordena imports | Ordena automáticamente |

### **Configuración de Hooks**

Ver archivo: `.pre-commit-config.yaml`

```yaml
repos:
  - repo: local
    hooks:
      - id: validate-notebook-nomenclature
        name: Validar nomenclatura de notebooks
        entry: python -m src.quality.validate_nomenclature --type notebooks
        language: system
        files: '^notebooks/.*\.ipynb$'
        pass_filenames: true
```

### **Saltar Hooks (Solo en Emergencias)**

```bash
# Saltar TODOS los hooks (NO RECOMENDADO)
git commit --no-verify -m "WIP: work in progress"

# Mejor: Saltar hook específico temporalmente
SKIP=validate-notebook-nomenclature git commit -m "mensaje"
```

⚠️ **ADVERTENCIA:** Solo usar `--no-verify` en casos excepcionales. Los hooks protegen la calidad del código.

---

## 🤖 Validación en CI/CD

### **GitHub Actions Workflow**

Archivo: `.github/workflows/validate-nomenclature.yml`

#### **¿Cuándo se Ejecuta?**

- ✅ En cada Pull Request
- ✅ En cada push a `main` o `develop`
- ✅ Solo valida archivos modificados (eficiente)

#### **¿Qué Valida?**

1. **Notebooks modificados** - Nomenclatura correcta
2. **Artifacts modificados** - Nomenclatura correcta
3. **Nombres legacy** - Bloqueo automático

#### **Ver Resultados**

En GitHub:
1. Ir a Pull Request
2. Click en "Checks" tab
3. Buscar "Validar estándar de nomenclatura"

**Ejemplo de salida:**
```
✅ Validando notebooks modificados...
✅ notebooks/BSL_ML_gld_test_01.ipynb cumple el estándar

✅ Validando artifacts modificados...
✅ artifacts/BSL_model_gld_test_v01.joblib cumple el estándar

✅ VALIDACIÓN COMPLETA EXITOSA
```

#### **Si Falla la Validación**

El workflow bloquea el merge del PR hasta que se corrijan los errores:

```
❌ Validar estándar de nomenclatura
   ❌ Notebook inválido: notebooks/test.ipynb

   El PR no puede ser mergeado hasta corregir los errores
```

---

## 🔍 Solución de Problemas

### **Problema 1: "ENFOQUE inválido"**

**Error:**
```
❌ Notebook inválido: XYZ_ML_gld_test_01.ipynb
   Razón: ENFOQUE 'XYZ' inválido. Debe ser uno de: {'BSL', 'ENR', 'CMP', 'GEN', 'SUM', 'EXP'}
```

**Solución:**
```bash
# Usar un ENFOQUE válido
mv notebooks/XYZ_ML_gld_test_01.ipynb notebooks/EXP_ML_gld_test_01.ipynb
```

**ENFOQUES válidos:**
- `BSL` - Baseline (modelos base)
- `ENR` - Enriched (modelos enriquecidos)
- `CMP` - Comparison (comparaciones)
- `GEN` - General (propósito general)
- `SUM` - Summary (resúmenes)
- `EXP` - Experimental (experimentos)

---

### **Problema 2: "LAYER inválido"**

**Error:**
```
❌ Artifact inválido: BSL_model_xyz_tfidf_v01.joblib
   Razón: LAYER 'xyz' inválido. Debe ser uno de: {'slv', 'gld', 'brz'}
```

**Solución:**
```bash
# Usar un LAYER válido
mv artifacts/BSL_model_xyz_tfidf_v01.joblib \
   artifacts/BSL_model_gld_tfidf_v01.joblib
```

**LAYERS válidos:**
- `brz` (bronze) - Datos crudos
- `slv` (silver) - Datos intermedios
- `gld` (gold) - Datos finales/producción

---

### **Problema 3: "VERSION faltante"**

**Error:**
```
❌ Artifact inválido: BSL_model_gld_tfidf.joblib
   Razón: VERSION faltante (debe ser v01, v02, etc.)
```

**Solución:**
```bash
# Agregar versión
mv artifacts/BSL_model_gld_tfidf.joblib \
   artifacts/BSL_model_gld_tfidf_v01.joblib
```

---

### **Problema 4: "Hooks no se ejecutan"**

**Síntomas:**
- Los commits se realizan sin validación
- No aparecen mensajes de pre-commit

**Solución:**
```bash
# 1. Verificar que estén instalados
pre-commit run --all-files

# 2. Reinstalar
pre-commit uninstall
pre-commit install

# 3. Verificar archivo de configuración
cat .pre-commit-config.yaml
```

---

### **Problema 5: "Hook falla con error extraño"**

**Solución:**
```bash
# Limpiar cache de pre-commit
pre-commit clean

# Reinstalar entornos
pre-commit install --install-hooks

# Volver a intentar
pre-commit run --all-files
```

---

## 📖 Estándares de Nomenclatura

### **Formato de Notebooks**

```
{ENFOQUE}_{TIPO}_{LAYER}_{MODELO}_{SEQ}.ipynb
```

**Componentes:**
- **ENFOQUE:** `BSL`, `ENR`, `CMP`, `GEN`, `SUM`, `EXP`
- **TIPO:** `EDA`, `ML`, `DL`, `VIZ`, `TEST`
- **LAYER:** `slv`, `gld`, `brz`
- **MODELO:** Nombre descriptivo (lowercase, snake_case)
- **SEQ:** Número de secuencia (01, 02, ...)

**Ejemplos válidos:**
```
✅ BSL_ML_gld_tfidf_lr_01.ipynb
✅ ENR_VIZ_gld_ontology_01.ipynb
✅ CMP_EDA_slv_temporal_01.ipynb
✅ EXP_DL_gld_bert_multilingual_01.ipynb
```

**Ejemplos inválidos:**
```
❌ baseline_model.ipynb              # No sigue formato
❌ BSL_ML_tfidf_01.ipynb             # Falta LAYER
❌ BSL_INVALID_gld_test_01.ipynb     # TIPO inválido
❌ BSL_ML_gld_TFidf_01.ipynb         # MODELO no está en lowercase
```

---

### **Formato de Artifacts**

```
{ENFOQUE}_{CATEGORIA}_{LAYER}_{NOMBRE}_{VERSION}.{EXT}
```

**Componentes:**
- **ENFOQUE:** `BSL`, `ENR`, `CMP`, `GEN`, `SUM`, `EXP`
- **CATEGORIA:** `model`, `vec`, `fe`, `pipeline`, `metric`, `config`, `split`, `data`, `viz`, `checkpoint`
- **LAYER:** `slv`, `gld`, `brz`
- **NOMBRE:** Nombre descriptivo (lowercase, snake_case)
- **VERSION:** `v01`, `v02`, `v03`, ...
- **EXT:** `.joblib`, `.json`, `.npy`, `.csv`, `.pt`, `.png`, `.pkl`, `.txt`, `.md`

**Ejemplos válidos:**
```
✅ BSL_model_gld_tfidf_lr_v01.joblib
✅ ENR_metric_gld_performance_v01.json
✅ GEN_config_gld_label_map_v01.json
✅ BSL_vec_gld_tfidf_v02.joblib
✅ CMP_data_gld_comparison_results_v01.csv
```

**Ejemplos inválidos:**
```
❌ tfidf_vectorizer.joblib           # Nombre legacy
❌ BSL_model_tfidf_v01.joblib        # Falta LAYER
❌ BSL_model_gld_tfidf.joblib        # Falta VERSION
❌ BSL_INVALID_gld_test_v01.joblib   # CATEGORIA inválida
```

---

### **Archivos Legacy Bloqueados**

Estos nombres están **prohibidos** y bloquean commits automáticamente:

```
❌ tfidf_vectorizer.joblib
❌ logreg_tfidf_baseline.joblib
❌ logistic_regression_baseline.joblib
❌ model_info.json
❌ metrics_baseline.json
❌ *_enriched.joblib
❌ *_baseline.json
```

**Usar en su lugar:**
```
✅ BSL_vec_gld_tfidf_v01.joblib
✅ BSL_model_gld_tfidf_lr_v01.joblib
✅ BSL_config_gld_model_info_v01.json
✅ BSL_metric_gld_tfidf_lr_v01.json
✅ ENR_model_gld_tfidf_lr_v01.joblib
```

---

## 📊 Métricas de Uso

### **Archivos Validados (Estado Actual)**

| Tipo | Total | Conformes | Legacy | % Conformidad |
|------|-------|-----------|--------|---------------|
| Notebooks | 5 | 5 | 0 | 100% ✅ |
| Artifacts | 32 | 0 | 32 | 0% ⚠️ |

**Nota:** Los 32 artifacts legacy son archivos históricos mantenidos en `Deprecated/` para compatibilidad. Los nuevos artifacts deben usar el estándar.

---

## 🎓 Mejores Prácticas

### **✅ Hacer**

1. **Instalar hooks al inicio:**
   ```bash
   make install-hooks
   ```

2. **Validar antes de commit:**
   ```bash
   make validate-nomenclature
   ```

3. **Usar comandos make:**
   ```bash
   make validate-notebooks
   make lint-all
   ```

4. **Revisar logs de CI/CD:**
   - Siempre antes de hacer merge
   - Corregir errores inmediatamente

5. **Nombrar archivos correctamente desde el inicio:**
   - Evita renombrar después
   - Menos fricción en el flujo de trabajo

### **❌ Evitar**

1. ❌ Usar `--no-verify` (saltar hooks)
2. ❌ Renombrar manualmente sin validar
3. ❌ Ignorar errores de CI/CD
4. ❌ Crear archivos con nombres legacy
5. ❌ Commitear archivos temporales

---

## 🔗 Referencias

### **Archivos del Sistema**

- **Configuración:** `.pre-commit-config.yaml`
- **Script de validación:** `src/quality/validate_nomenclature.py`
- **GitHub Actions:** `.github/workflows/validate-nomenclature.yml`
- **Comandos Make:** `Makefile`

### **Documentación Relacionada**

- **Guía completa:** `Documents/References/GUIA_VALIDACION_NOMENCLATURA.md`
- **Reorganización:** `Documents/References/REORGANIZACION_VALIDACION.md`
- **Commit exitoso:** `Documents/References/COMMIT_EXITOSO.md`
- **README principal:** `README.md#nomenclatura-de-artifacts`
- **Implementación:** `src/utils/artifact_paths.py`

---

## 📞 Soporte

### **Problemas Comunes**

1. Ver [Solución de Problemas](#solución-de-problemas)
2. Revisar logs de pre-commit: `pre-commit run --all-files --verbose`
3. Verificar archivo de configuración: `.pre-commit-config.yaml`

### **Reportar Issues**

Si encuentras un problema:

1. Verificar que los hooks estén instalados: `pre-commit --version`
2. Limpiar cache: `pre-commit clean`
3. Reinstalar: `make install-hooks`
4. Documentar el error y contexto
5. Crear issue en GitHub

---

**Última actualización:** 4 de Noviembre, 2025
**Versión del sistema:** 1.0.0
**Mantenedor:** Felipe Rosero
**Estado:** ✅ Activo en Producción
