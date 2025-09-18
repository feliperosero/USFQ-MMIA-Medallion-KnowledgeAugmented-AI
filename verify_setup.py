#!/usr/bin/env python3
"""
Script de verificación del entorno de desarrollo
Ejecuta: python verify_setup.py
"""

import sys
import os
from pathlib import Path

def main():
    print("🧪 Verificando configuración del entorno...")
    print("=" * 50)
    
    # Verificar Python
    print(f"🐍 Python: {sys.version}")
    print(f"📍 Ejecutable: {sys.executable}")
    
    # Verificar directorio del proyecto
    project_root = Path(__file__).parent
    print(f"📁 Directorio del proyecto: {project_root}")
    
    # Verificar variables de entorno
    env_vars = ['PROJECT_ROOT', 'PYTHONPATH', 'DATA_DIR', 'ARTIFACTS_DIR']
    print("\n🔧 Variables de entorno:")
    for var in env_vars:
        value = os.environ.get(var, 'No configurada')
        print(f"   {var}: {value}")
    
    # Verificar dependencias críticas
    print("\n📦 Dependencias críticas:")
    critical_packages = {
        'pandas': 'pandas',
        'numpy': 'numpy', 
        'sklearn': 'scikit-learn',
        'polars': 'polars',
        'praw': 'praw',
        'joblib': 'joblib'
    }
    
    all_good = True
    for import_name, package_name in critical_packages.items():
        try:
            module = __import__(import_name)
            version = getattr(module, '__version__', 'versión desconocida')
            print(f"   ✅ {package_name}: {version}")
        except ImportError:
            print(f"   ❌ {package_name}: No instalado")
            all_good = False
    
    # Verificar estructura del proyecto
    print("\n📂 Estructura del proyecto:")
    important_dirs = ['src', 'data', 'artifacts', 'notebooks']
    for dir_name in important_dirs:
        dir_path = project_root / dir_name
        if dir_path.exists():
            print(f"   ✅ {dir_name}/")
        else:
            print(f"   ❌ {dir_name}/ (no encontrado)")
    
    # Verificar archivos de configuración
    print("\n⚙️  Archivos de configuración:")
    config_files = [
        'activate_env.sh',
        '.envrc', 
        '.zsh_project_config',
        '.vscode/settings.json',
        'requirements.txt'
    ]
    
    for file_name in config_files:
        file_path = project_root / file_name
        if file_path.exists():
            print(f"   ✅ {file_name}")
        else:
            print(f"   ⚠️  {file_name} (no encontrado)")
    
    print("\n" + "=" * 50)
    if all_good:
        print("🎉 ¡Entorno configurado correctamente!")
        print("\n💡 Próximos pasos:")
        print("   1. Ejecuta: activate-reddit (desde cualquier directorio)")
        print("   2. O simplemente navega al directorio del proyecto")
        print("   3. En VS Code, todo debería funcionar automáticamente")
    else:
        print("⚠️  Hay algunos problemas que necesitan atención")
        print("💡 Consulta ENVIRONMENT_SETUP.md para más detalles")

if __name__ == "__main__":
    main()
