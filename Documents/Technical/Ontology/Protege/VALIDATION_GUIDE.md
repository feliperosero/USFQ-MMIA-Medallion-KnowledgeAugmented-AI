# Guía de Validación RRO - Post-Corrección

Esta guía documenta el proceso de validación de la ontología RRO después de aplicar las correcciones automáticas del 2025-10-28.

## 📦 Archivos modificados

Los siguientes archivos fueron corregidos según el informe de validación:

- ✅ `rr-core.ttl` - Ontología central
- ✅ `rr-domain.ttl` - Conceptos de dominio
- ✅ `rr-sentiment.ttl` - Módulo de sentimiento
- ✅ `rr-shapes.ttl` - Restricciones SHACL

## 🔧 Correcciones aplicadas

### CRÍTICAS (prioridad alta)
1. **ConceptScheme corregido**: `rrdom:TechSci` → `rrdom:ContextoCienciaTecnologia`
2. **Propiedades SKOS**: Agregado `skos:inScheme` a conceptos top-level
3. **Shapes obligatorios**: Validación de `rr:publicadoPor` y `rr:enSubreddit`

### RECOMENDADAS (prioridad media)
4. **Severity ajustado**: `rr:longitudTexto` ahora genera `sh:Warning`
5. **Punning eliminado**: Sentimientos solo como individuos (no clases)
6. **Clave única**: `owl:hasKey` agregada a `rr:Post`
7. **Patrón identificador**: Validación regex `^[0-9a-z]+$`
8. **Consistencia etiqueta/probabilidades**: Constraint SPARQL agregado

Ver detalles completos en [`CHANGELOG_RRO_2025-10-28.md`](./CHANGELOG_RRO_2025-10-28.md)

---

## 🚀 Validación con pyshacl

### Prerrequisitos

```bash
# Instalar pyshacl
pip install pyshacl

# Verificar instalación
pyshacl --version
```

### Opción 1: Script automático (RECOMENDADO)

```bash
cd src/ontology/ontology_protege

# Validar con archivo de instancias
./validate_rro.sh ruta/a/instances.ttl

# Validar con archivo vacío (solo sintaxis)
./validate_rro.sh instances_empty.ttl
```

**Salida esperada**:
- Reportes generados en `validation_reports/`
- Informe Markdown con resumen ejecutivo
- Código de salida 0 si conforma, 1 si hay violaciones

### Opción 2: Comando manual

```bash
pyshacl -s rr-shapes.ttl \
        -e rr-core.ttl \
        -e rr-domain.ttl \
        -e rr-sentiment.ttl \
        -d instances.ttl \
        -f human \
        -m
```

**Parámetros**:
- `-s`: Archivo SHACL (shapes)
- `-e`: Ontologías extra (importadas)
- `-d`: Archivo de datos/instancias
- `-f`: Formato output (human, turtle, json-ld)
- `-m`: Modo metashacl (valida que shapes sean válidos)

---

## 📊 Interpretación de resultados

### Caso 1: Validación exitosa ✅

```
Conforms: True
```

**Significado**: Todas las instancias cumplen con las restricciones SHACL.

**Acciones**:
- ✓ Ontología lista para producción
- ✓ Documentar en tesis
- ✓ Commit con mensaje descriptivo

### Caso 2: Violaciones detectadas ⚠️

```
Conforms: False
Validation Report:
  - rr:PostShape violation: ...
```

**Clasificar por severidad**:

| Severidad | Nivel | Acción requerida |
|-----------|-------|-----------------|
| `sh:Violation` | **Crítico** | Corregir ANTES de deployment |
| `sh:Warning` | Advertencia | Revisar, no bloquea producción |
| `sh:Info` | Informativo | Opcional, para análisis |

**Tipos de violaciones esperadas** (post-corrección):

1. **Warnings de longitud**:
   ```
   sh:Warning: Texto demasiado corto: rr:longitudTexto < 40
   ```
   - **Causa**: Posts con texto breve
   - **Acción**: Revisar si es válido (ej: título sin selftext)

2. **Inconsistencia etiqueta/probabilidades**:
   ```
   rr:etiquetaSentimiento no coincide con probabilidad máxima
   ```
   - **Causa**: Etiqueta manual vs predicción automática
   - **Acción**: Revisar lógica de asignación de etiquetas

3. **Autor/Subreddit faltante**:
   ```
   rr:publicadoPor debe apuntar a exactamente 1 rr:Author
   ```
   - **Causa**: Instancia sin metadata completa
   - **Acción**: Completar datos de origen

---

## 🧪 Casos de prueba recomendados

### Test 1: Instancia mínima válida

```turtle
@prefix rr: <http://wfrp.ia/ontologia/ia-sentimiento#> .
@prefix rrsent: <http://wfrp.ia/sentimiento/core#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:post001 a rr:Post ;
  rr:identificador "abc123def" ;
  rr:fechaCreacion "2025-10-28T10:30:00Z"^^xsd:dateTime ;
  rr:publicadoPor :author001 ;
  rr:enSubreddit :subreddit_ai ;
  rr:idiomaDetectado "es" ;
  rr:longitudTexto 150 ;
  rr:etiquetaSentimiento rrsent:Positivo ;
  rr:probPos 0.70 ;
  rr:probNeu 0.20 ;
  rr:probNeg 0.10 .

:author001 a rr:Author .
:subreddit_ai a rr:Subreddit .
```

**Resultado esperado**: ✅ Conforms: True

### Test 2: Violación de identificador

```turtle
:post002 a rr:Post ;
  rr:identificador "POST_002_MAYUS" ;  # ❌ No cumple patrón ^[0-9a-z]+$
  # ... resto de propiedades
```

**Resultado esperado**: ❌ Violation: identificador debe ser alfanumérico base36

### Test 3: Inconsistencia etiqueta

```turtle
:post003 a rr:Post ;
  rr:etiquetaSentimiento rrsent:Positivo ;  # ❌ No coincide con max(probs)
  rr:probPos 0.10 ;  # Negativo es máximo
  rr:probNeu 0.20 ;
  rr:probNeg 0.70 ;
  # ... resto
```

**Resultado esperado**: ❌ Violation: etiquetaSentimiento no coincide con probabilidad máxima

---

## 🔍 Debugging común

### Error: "Namespace prefix not defined"

**Causa**: Faltan prefijos en archivo de instancias

**Solución**:
```turtle
@prefix rr: <http://wfrp.ia/ontologia/ia-sentimiento#> .
@prefix rrsent: <http://wfrp.ia/sentimiento/core#> .
@prefix rrdom: <http://wfrp.ia/dominio/ciencia-tecnologia#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
```

### Error: "Cannot import ontology"

**Causa**: Rutas relativas incorrectas en `owl:imports`

**Solución**: Usar rutas absolutas o URLs estables

### Warning: "Probabilidades no normalizadas"

**Causa**: `probPos + probNeu + probNeg ≠ 1.0`

**Solución**: Ajustar valores para que sumen 1.0 (tolerancia ±0.02)

---

## 📈 Métricas de calidad

Después de validar, revisar:

| Métrica | Objetivo | Comando |
|---------|----------|---------|
| **Conformidad** | 100% | `grep "Conforms: True"` |
| **Violaciones críticas** | 0 | `grep "sh:Violation"` |
| **Warnings aceptables** | <5% instancias | `grep "sh:Warning" \| wc -l` |
| **Cobertura de shapes** | >90% propiedades | Revisión manual |

---

## 📚 Referencias

- **SHACL Spec**: https://www.w3.org/TR/shacl/
- **pyshacl Docs**: https://github.com/RDFLib/pySHACL
- **SKOS Primer**: https://www.w3.org/TR/skos-primer/
- **OWL2 hasKey**: https://www.w3.org/TR/owl2-syntax/#Keys

---

## ✅ Checklist final

Antes de considerar la ontología validada:

- [ ] Script de validación ejecutado sin errores
- [ ] Conforms: True o solo warnings aceptables
- [ ] Changelog documentado y revisado
- [ ] Casos de prueba pasando
- [ ] Commit realizado con tag de versión
- [ ] Ontología cargada en Protégé sin errores
- [ ] Reasoner ejecutado (Pellet/HermiT) sin inconsistencias
- [ ] Documentación de tesis actualizada

---

**Última actualización**: 2025-10-28  
**Autor**: GitHub Copilot (Claude 4.5)  
**Versión RRO**: 0.5
