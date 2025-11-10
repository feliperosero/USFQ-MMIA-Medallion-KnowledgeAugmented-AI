#!/usr/bin/env bash

# Script de activación ligero y robusto para VS Code
# Este script no falla nunca, solo configura variables si es posible

# Obtener directorio del proyecto de manera segura
PROJECT_DIR=""
if [[ -n "${BASH_SOURCE[0]}" ]]; then
    PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
elif [[ -n "$PWD" ]]; then
    PROJECT_DIR="$PWD"
fi

# Solo proceder si encontramos el directorio
if [[ -n "$PROJECT_DIR" && -d "$PROJECT_DIR" ]]; then
    # Configurar variables de entorno básicas
    export PROJECT_ROOT="$PROJECT_DIR"
    export PYTHONPATH="$PROJECT_DIR/src:${PYTHONPATH}"
    export DATA_DIR="$PROJECT_DIR/data"
    export ARTIFACTS_DIR="$PROJECT_DIR/artifacts"
    export LOGS_DIR="$PROJECT_DIR/logs"
    
    # Solo mostrar mensaje si estamos en modo interactivo
    if [[ $- == *i* ]]; then
        echo "🔧 Entorno del proyecto configurado"
        echo "📁 Directorio: $PROJECT_DIR"
        
        # Verificar si tenemos herramientas disponibles
        if command -v make >/dev/null 2>&1; then
            echo "💡 Ejecuta 'make help' para ver comandos disponibles"
        fi
    fi
fi

# Nunca fallar - siempre retornar éxito
true
