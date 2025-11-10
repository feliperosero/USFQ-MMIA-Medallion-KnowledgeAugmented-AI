# 📊 Visualizaciones de la Ontología RRO

Este directorio contiene las visualizaciones generadas del análisis de la **Reddit Research Ontology (RRO) v0.5**.

## 📁 Archivos Generados

### Visualizaciones Interactivas (HTML)
1. **`stats_overview.html`**
   - Gráfico de barras interactivo con estadísticas generales
   - Muestra distribución de clases, propiedades, conceptos SKOS, etc.
   - **Cómo usar**: Abrir en navegador web

2. **`ontology_graph_interactive.html`** ⭐
   - Grafo interactivo completo de la ontología
   - Incluye clases, propiedades y conceptos SKOS
   - **Funcionalidades**:
     - Zoom y pan
     - Hover para ver detalles de nodos
     - Código de colores por tipo de entidad
   - **Cómo usar**: Abrir en navegador web (Chrome/Firefox recomendado)

### Imágenes Estáticas
3. **`class_hierarchy.png`**
   - Diagrama de jerarquía de clases OWL
   - Muestra relaciones `rdfs:subClassOf`
   - Formato: PNG 300 DPI
   - **Uso**: Incluir en documentación/tesis

### Datos Exportados
4. **`skos_concepts.csv`**
   - Lista completa de conceptos SKOS
   - Columnas: Concepto, Etiqueta, Esquema, Concepto Superior, Es Top Concept
   - **Uso**: Análisis en Excel/Python/R

5. **`ontology_summary.json`**
   - Resumen técnico completo en formato JSON
   - Incluye:
     - Estadísticas de componentes
     - Métricas de grafos
     - Metadatos del análisis
   - **Uso**: Procesamiento automático, documentación

---

## 🎨 Código de Colores (Grafos)

| Color | Tipo de Entidad |
|-------|-----------------|
| 🔵 Azul | Clases OWL |
| 🔴 Rojo | Object Properties |
| 🟠 Naranja | Data Properties |
| 🟢 Verde | Conceptos SKOS |
| 🟣 Púrpura | Named Individuals |

---

## 📊 Estadísticas Principales

**Componentes OWL**:
- Clases: ~40
- Object Properties: ~15
- Data Properties: ~10
- Annotation Properties: ~15

**Componentes SKOS**:
- Conceptos SKOS: ~15
- ConceptSchemes: ~2

**Validación SHACL**:
- NodeShapes: ~2
- PropertyShapes: Múltiples (embebidas)

*(Números aproximados, ver `ontology_summary.json` para datos exactos)*

---

## 🔍 Cómo Usar las Visualizaciones

### Para Presentaciones
1. Abrir `ontology_graph_interactive.html` en navegador
2. Hacer zoom a sección relevante
3. Capturar pantalla (Cmd+Shift+4 en Mac)
4. Incluir en slides

### Para Documentación de Tesis
1. Usar `class_hierarchy.png` directamente (alta resolución)
2. Exportar `stats_overview.html` como PDF desde navegador
3. Incluir tablas de `skos_concepts.csv`

### Para Análisis Técnico
1. Cargar `ontology_summary.json` en Python/JavaScript
2. Importar `skos_concepts.csv` en pandas
3. Usar datos para métricas de calidad

---

## 📝 Notebook Fuente

Todas estas visualizaciones fueron generadas por:
- **Notebook**: `notebooks/03_gold_ontology_viz.ipynb`
- **Fecha**: 2025-10-28
- **Autor**: Felipe Rosero

Para regenerar las visualizaciones:
```bash
cd notebooks
jupyter notebook 03_gold_ontology_viz.ipynb
# Ejecutar todas las celdas (Cell > Run All)
```

---

## 🎓 Referencias para Tesis

### Capítulo 3 - Metodología
- Figura: `class_hierarchy.png`
- Tabla: Estadísticas de `ontology_summary.json`

### Capítulo 4 - Implementación
- Figura: Screenshot de `ontology_graph_interactive.html`
- Descripción: "Se desarrolló una ontología con X clases, Y propiedades..."

### Capítulo 5 - Resultados
- Tabla: Análisis de conceptos SKOS (`skos_concepts.csv`)
- Figura: Gráficos de `stats_overview.html`

### Anexos
- Archivo completo: `ontology_summary.json`
- Lista de conceptos: `skos_concepts.csv`

---

## ⚠️ Notas Importantes

1. **Los archivos HTML requieren JavaScript** habilitado en el navegador
2. **No modificar los archivos JSON manualmente** (regenerar desde notebook)
3. **Versión de la ontología**: Asegurarse de usar archivos TTL correctos (post-corrección 2025-10-28)

---

## 🔗 Links Relacionados

- [Ontología RRO](../src/ontology/ontology_protege/)
- [Changelog RRO](../src/ontology/ontology_protege/CHANGELOG_RRO_2025-10-28.md)
- [Guía de Validación](../src/ontology/ontology_protege/VALIDATION_GUIDE.md)

---

**Última actualización**: 2025-10-28  
**Mantenedor**: GitHub Copilot
