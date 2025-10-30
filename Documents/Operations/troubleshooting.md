# 🛠️ GUÍA DE SOLUCIÓN DE PROBLEMAS - TERMINAL

## 🚨 Error: Terminal Process Failed (Exit Code 127)

**Problema resuelto:** El error `terminal process failed to launch (exit code: 127)` ha sido corregido.

### ✅ **Solución Implementada**

1. **Scripts mejorados:** Se crearon versiones robustas que no fallan
   - `activate_env.sh` - Versión completa con validaciones
   - `activate_env_simple.sh` - Versión ligera que nunca falla

2. **Configuración VS Code actualizada:** Múltiples perfiles de terminal
   - "Project Environment" (por defecto) - Activación básica
   - "Full Project Environment" - Activación completa
   - "Standard ZSH" - Terminal estándar sin modificaciones

### 🔧 **Opciones Disponibles**

#### Opción 1: Activación Automática (Recomendado)
Las nuevas terminales en VS Code ahora se configuran automáticamente.

#### Opción 2: Activación Manual
```bash
# Activación completa
source activate_env.sh

# Activación básica (nunca falla)  
source activate_env_simple.sh

# Usando alias
activate-reddit          # Activación completa
activate-reddit-simple   # Activación básica
```

#### Opción 3: Cambiar Perfil de Terminal en VS Code
1. Abrir Command Palette (Cmd+Shift+P)
2. Buscar "Terminal: Select Default Profile"
3. Elegir entre:
   - "Project Environment" (recomendado)
   - "Full Project Environment" 
   - "Standard ZSH"

### 🧪 **Verificación**

Para verificar que todo funciona:

```bash
# Verificar configuración básica
echo $PROJECT_ROOT
echo $PYTHONPATH

# Verificar comandos disponibles
make help

# Verificar entorno completo
make validate
```

### 🔍 **Diagnóstico Adicional**

Si aún tienes problemas:

1. **Verificar permisos:**
   ```bash
   ls -la activate_env*.sh
   # Deberían tener permisos de ejecución (+x)
   ```

2. **Probar scripts manualmente:**
   ```bash
   bash activate_env_simple.sh  # No debería fallar nunca
   bash activate_env.sh         # Puede mostrar advertencias pero no falla
   ```

3. **Verificar configuración VS Code:**
   ```bash
   cat .vscode/settings.json | grep -A 10 "terminal.integrated"
   ```

### 🚀 **Configuración Recomendada**

Para la mejor experiencia:
- Usar "Project Environment" como terminal por defecto
- Tener `activate-reddit-simple` como respaldo
- Ejecutar `make validate` periódicamente

### 💡 **Comandos de Recuperación**

Si algo sale mal:
```bash
# Resetear configuración de terminal
rm .vscode/settings.json
# Luego reiniciar VS Code

# Recargar configuración ZSH
source ~/.zshrc

# Verificar entorno manualmente
python verify_setup.py
```

---

**Estado:** ✅ **PROBLEMA RESUELTO**  
**Fecha:** 17 de Septiembre, 2025
