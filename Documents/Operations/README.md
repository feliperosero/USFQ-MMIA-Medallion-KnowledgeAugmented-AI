# 📚 Manual de Operaciones

**Proyecto:** Análisis de Sentimiento en Reddit
**Versión:** 1.0.0
**Última actualización:** 4 de Noviembre, 2025

---

## 📋 Contenido

Este directorio contiene toda la documentación operacional del proyecto.

### **🔧 Configuración y Setup**

- **[Environment Setup](environment-setup.md)** - Configuración del entorno de desarrollo
  - Instalación de dependencias
  - Configuración de Python
  - Variables de entorno
  - Activación del entorno virtual

### **🛡️ Sistema de Validación** ⭐ NUEVO

- **[Validation System](validation-system.md)** - Sistema de validación de nomenclatura
  - Pre-commit hooks automáticos
  - Validación de notebooks y artifacts
  - Comandos Make disponibles
  - Solución de problemas
  - Estándares de nomenclatura completos

  **Inicio rápido:**
  ```bash
  # Instalar sistema de validación
  make install-hooks

  # Validar antes de commit
  make validate-nomenclature
  ```

### **🧪 Testing**

- **[Testing Guide](testing-guide.md)** - Guía de pruebas
  - Estrategia de testing
  - Ejecución de tests
  - Coverage
  - Tests de integración

### **🚀 Deployment**

- **[Deployment](deployment.md)** - Guía de despliegue
  - Preparación para producción
  - Proceso de deployment
  - Rollback
  - Monitoreo

### **🔍 Troubleshooting**

- **[Troubleshooting](troubleshooting.md)** - Solución de problemas comunes
  - Errores frecuentes
  - Debugging
  - Logs
  - Performance

---

## 🚀 Inicio Rápido

### **Para Nuevos Desarrolladores**

1. **Configurar entorno:**
   ```bash
   # Ver: environment-setup.md
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Instalar sistema de validación:**
   ```bash
   # Ver: validation-system.md
   make install-hooks
   ```

3. **Ejecutar tests:**
   ```bash
   # Ver: testing-guide.md
   make test
   ```

4. **Validar nomenclatura:**
   ```bash
   # Ver: validation-system.md
   make validate-nomenclature
   ```

---

## 📊 Flujo de Trabajo Diario

### **1. Desarrollo**

```bash
# Activar entorno
source .venv/bin/activate

# Crear rama
git checkout -b feature/nueva-funcionalidad

# Desarrollar...
# Notebooks: BSL_ML_gld_nombre_01.ipynb
# Artifacts: BSL_model_gld_nombre_v01.joblib
```

### **2. Validación**

```bash
# Validar nomenclatura
make validate-nomenclature

# Ejecutar tests
make test

# Linting
make lint-all
```

### **3. Commit**

```bash
# Agregar cambios
git add .

# Commit (hooks se ejecutan automáticamente)
git commit -m "feat: descripción del cambio"

# Push
git push origin feature/nueva-funcionalidad
```

### **4. Pull Request**

1. Crear PR en GitHub
2. GitHub Actions valida automáticamente
3. Revisar checks (deben estar todos en ✅)
4. Hacer merge cuando todo esté verde

---

## 🛡️ Sistema de Validación (Resumen)

### **Validaciones Automáticas**

Cada commit ejecuta automáticamente:

- ✅ **Nomenclatura de notebooks** - Formato correcto
- ✅ **Nomenclatura de artifacts** - Formato correcto
- ✅ **Bloqueo de legacy** - Previene nombres antiguos
- ✅ **Formateo (Black)** - Código Python limpio
- ✅ **Linting (flake8)** - Sin errores de estilo
- ✅ **Imports (isort)** - Imports ordenados
- ✅ **Trailing whitespace** - Sin espacios extra
- ✅ **YAML/JSON** - Sintaxis válida

### **Comandos Clave**

```bash
# Validación completa
make validate-nomenclature

# Validar notebooks
make validate-notebooks

# Validar artifacts
make validate-artifacts

# Linting completo
make lint-all

# Instalar hooks
make install-hooks
```

### **Estándares de Nomenclatura**

**Notebooks:**
```
{ENFOQUE}_{TIPO}_{LAYER}_{MODELO}_{SEQ}.ipynb
Ejemplo: BSL_ML_gld_tfidf_lr_01.ipynb
```

**Artifacts:**
```
{ENFOQUE}_{CATEGORIA}_{LAYER}_{NOMBRE}_{VERSION}.{EXT}
Ejemplo: BSL_model_gld_tfidf_lr_v01.joblib
```

Ver [validation-system.md](validation-system.md) para detalles completos.

---

## 📖 Documentación Adicional

### **Arquitectura**
- `Documents/Architecture/` - Diseño del sistema

### **Documentación Técnica**
- `Documents/Technical/` - Especificaciones técnicas

### **Documentación Funcional**
- `Documents/Functional/` - Requisitos funcionales

### **Referencias**
- `Documents/References/` - Guías y referencias
  - `GUIA_VALIDACION_NOMENCLATURA.md` - Guía detallada de validación
  - `COMMIT_EXITOSO.md` - Documentación del commit del sistema
  - `REORGANIZACION_VALIDACION.md` - Historia de la reorganización

---

## 🎯 Objetivos del Manual

Este manual de operaciones tiene como objetivo:

1. ✅ **Facilitar onboarding** - Nuevos desarrolladores pueden empezar rápido
2. ✅ **Estandarizar procesos** - Todos usan los mismos procedimientos
3. ✅ **Prevenir errores** - Validaciones automáticas detectan problemas temprano
4. ✅ **Mantener calidad** - Código consistente y bien formateado
5. ✅ **Documentar decisiones** - Registro de por qué se hace cada cosa

---

## 🔄 Mantenimiento

### **Actualizar Documentación**

Cuando hagas cambios significativos:

1. Actualizar el documento correspondiente
2. Actualizar este índice si es necesario
3. Actualizar fecha de "Última actualización"
4. Commitear con mensaje descriptivo

### **Revisar Periódicamente**

- 📅 **Mensual:** Revisar troubleshooting, agregar problemas nuevos
- 📅 **Trimestral:** Revisar todo el manual, actualizar versiones
- 📅 **Anual:** Refactorizar si hay cambios mayores

---

## 📞 Contacto

**Mantenedor:** Felipe Rosero
**Proyecto:** Análisis de Sentimiento en Reddit
**Repositorio:** github.com/feliperosero/analisis_sentimental_reddit
**Branch principal:** develop

---

## ✅ Checklist para Nuevos Desarrolladores

- [ ] Leer [environment-setup.md](environment-setup.md)
- [ ] Configurar entorno Python
- [ ] Instalar dependencias: `pip install -r requirements.txt`
- [ ] Leer [validation-system.md](validation-system.md)
- [ ] Instalar pre-commit hooks: `make install-hooks`
- [ ] Probar validación: `make validate-nomenclature`
- [ ] Ejecutar tests: `make test`
- [ ] Leer estándares de nomenclatura
- [ ] Hacer primer commit de prueba
- [ ] Verificar que hooks funcionen correctamente

Una vez completado, estás listo para contribuir al proyecto! 🚀

---

**Versión:** 1.0.0
**Última actualización:** 4 de Noviembre, 2025
