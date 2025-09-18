#!/usr/bin/env bash

# Script de activación del entorno de desarrollo
# Uso: source activate_env.sh o ./activate_env.sh

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_PATH="${PROJECT_DIR}/.venv"

echo "🚀 Configurando entorno de desarrollo para análisis sentimental..."

# Verificar si existe el entorno virtual
if [[ ! -d "${VENV_PATH}" ]]; then
    echo "❌ No se encontró el entorno virtual en ${VENV_PATH}"
    echo "💡 Ejecuta: python -m venv .venv && pip install -r requirements.txt"
    return 1 2>/dev/null || exit 1
fi

# Intentar activar el entorno virtual solo si existe el archivo activate
if [[ -f "${VENV_PATH}/bin/activate" ]]; then
    source "${VENV_PATH}/bin/activate"
    echo "✅ Entorno virtual activado"
else
    echo "ℹ️  Usando entorno Python existente (conda/sistema)"
    # Configurar el PATH para usar el python del entorno
    export PATH="${VENV_PATH}/bin:${PATH}"
fi

# Configurar variables de entorno
export PROJECT_ROOT="${PROJECT_DIR}"
export PYTHONPATH="${PROJECT_DIR}/src:${PYTHONPATH}"
export DATA_DIR="${PROJECT_DIR}/data"
export ARTIFACTS_DIR="${PROJECT_DIR}/artifacts"
export LOGS_DIR="${PROJECT_DIR}/logs"

# Cambiar al directorio del proyecto
cd "${PROJECT_DIR}"

# Mostrar información del entorno
echo "📁 Directorio: $(pwd)"

# Verificar qué python usar
if [[ -f "${VENV_PATH}/bin/python" ]]; then
    PYTHON_CMD="${VENV_PATH}/bin/python"
    PIP_CMD="${VENV_PATH}/bin/pip"
else
    PYTHON_CMD="python"
    PIP_CMD="pip"
fi

echo "🐍 Python: $(which ${PYTHON_CMD})"
echo "📦 Pip: $(which ${PIP_CMD})"

# Verificar la versión de Python con manejo de errores
if command -v ${PYTHON_CMD} >/dev/null 2>&1; then
    echo "🧪 Versión de Python: $(${PYTHON_CMD} --version)"
else
    echo "⚠️  Python no encontrado en la ruta especificada"
    return 1 2>/dev/null || exit 1
fi

# Verificar dependencias críticas
echo "🔍 Verificando dependencias críticas..."
if command -v ${PYTHON_CMD} >/dev/null 2>&1; then
    ${PYTHON_CMD} -c "
import sys
critical_packages = ['pandas', 'numpy', 'sklearn', 'polars', 'praw', 'joblib']
missing = []
for package in critical_packages:
    try:
        __import__(package)
        print(f'✅ {package}')
    except ImportError:
        missing.append(package)
        print(f'❌ {package}')

if missing:
    print(f'\\n⚠️  Paquetes faltantes: {missing}')
    print('💡 Ejecuta: pip install -r requirements.txt')
else:
    print('\\n🎉 Todas las dependencias críticas están disponibles')
" 2>/dev/null || echo "⚠️  No se pudo verificar dependencias"
else
    echo "⚠️  No se puede verificar dependencias: Python no disponible"
fi

echo ""
echo "🎯 Entorno listo para desarrollo"
echo "💡 Comandos útiles:"
echo "   - make help           # Ver comandos disponibles"
echo "   - jupyter lab         # Abrir Jupyter Lab"
echo "   - python src/ingest.py # Ejecutar ingesta de datos"
echo ""
