# Configuración de Entorno Automático

Este proyecto incluye varias opciones para activar automáticamente el entorno virtual cuando abres una terminal. Elige la que mejor se adapte a tu flujo de trabajo.

## 🚀 Opción 1: Script Manual (Más Simple)

Ejecuta este comando cada vez que abras una terminal en el proyecto:

```bash
# Activación completa (con verificaciones)
source activate_env.sh

# Activación básica (nunca falla)  
source activate_env_simple.sh
```

O usa los alias:
```bash
activate-reddit           # Activación completa
activate-reddit-simple    # Activación básica
```

## 🔧 Opción 2: Configuración Automática en ZSH (Recomendado)

1. Agrega esta línea a tu archivo `~/.zshrc`:
```bash
echo 'source "/Users/feliperosero/Library/CloudStorage/OneDrive-UniversidadSanFranciscodeQuito/USFQ/Maestría en Inteligencia Artificial/Tesis/PRY_Ingenieria_Caracteristicas/tesis-analisis-sentimantal-reddit-v2/.zsh_project_config"' >> ~/.zshrc
```

2. Recarga tu configuración:
```bash
source ~/.zshrc
```

3. Ahora tendrás:
   - **Activación automática**: Cuando navegues al directorio del proyecto
   - **Alias rápido**: `activate-reddit` desde cualquier lugar

## 🏢 Opción 3: VS Code (Automático en VS Code)

Ya está configurado! VS Code automáticamente:
- Usará el entorno virtual correcto
- Establecerá las variables de entorno
- Configurará el terminal por defecto

**Perfiles de terminal disponibles:**
- "Project Environment" (por defecto) - Configuración básica
- "Full Project Environment" - Configuración completa con verificaciones
- "Standard ZSH" - Terminal estándar sin modificaciones

Para cambiar el perfil: Cmd+Shift+P → "Terminal: Select Default Profile"

## 📁 Opción 4: direnv (Para usuarios avanzados)

Si tienes `direnv` instalado:

1. Instala direnv si no lo tienes:
```bash
brew install direnv
```

2. Agrega a tu `~/.zshrc`:
```bash
eval "$(direnv hook zsh)"
```

3. Permite el archivo `.envrc`:
```bash
direnv allow
```

## 🧪 Verificación

Para verificar que todo funciona correctamente:

```bash
# Deberías ver información del entorno
python --version
which python
pip list | grep pandas
```

## 📋 Comandos Útiles Disponibles

Una vez activado el entorno:
- `jupyter lab` - Abrir Jupyter Lab
- `python src/ingest.py` - Ejecutar ingesta de datos
- `make help` - Ver comandos disponibles (si existe Makefile)

## 🔧 Variables de Entorno Configuradas

- `PROJECT_ROOT`: Directorio raíz del proyecto
- `PYTHONPATH`: Incluye `./src` automáticamente  
- `DATA_DIR`: Directorio de datos
- `ARTIFACTS_DIR`: Directorio de artefactos/modelos
- `LOGS_DIR`: Directorio de logs

## 🆘 Solución de Problemas

Si el entorno no se activa:
1. Verifica que existe `.venv/bin/activate` o que conda está configurado
2. Ejecuta `activate_env.sh` manualmente para ver errores
3. Verifica que las rutas en los archivos de configuración sean correctas
