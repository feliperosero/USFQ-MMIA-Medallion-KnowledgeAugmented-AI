#!/usr/bin/env bash
#
# Script de validación automática de la ontología RRO
# Ejecuta pyshacl y genera informe en Markdown
#
# Uso: ./validate_rro.sh [instances.ttl]
#

set -e

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Directorio de la ontología
ONTO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
INSTANCES_FILE="${1:-instances.ttl}"

echo -e "${BLUE}╔════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║  RRO Ontology Validation Script (pyshacl)             ║${NC}"
echo -e "${BLUE}║  Reddit Research Ontology - Versión 0.5               ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════╝${NC}"
echo ""

# Verificar pyshacl instalado
if ! command -v pyshacl &> /dev/null; then
    echo -e "${RED}❌ Error: pyshacl no está instalado${NC}"
    echo -e "${YELLOW}Instalación:${NC} pip install pyshacl"
    exit 1
fi

# Verificar archivos de ontología
CORE="${ONTO_DIR}/rr-core.ttl"
DOMAIN="${ONTO_DIR}/rr-domain.ttl"
SENTIMENT="${ONTO_DIR}/rr-sentiment.ttl"
SHAPES="${ONTO_DIR}/rr-shapes.ttl"

for file in "$CORE" "$DOMAIN" "$SENTIMENT" "$SHAPES"; do
    if [ ! -f "$file" ]; then
        echo -e "${RED}❌ Error: No se encuentra $file${NC}"
        exit 1
    fi
done

echo -e "${GREEN}✓${NC} Archivos de ontología encontrados"

# Verificar archivo de instancias
if [ ! -f "$INSTANCES_FILE" ]; then
    echo -e "${YELLOW}⚠️  Warning: Archivo de instancias no encontrado: $INSTANCES_FILE${NC}"
    echo -e "${YELLOW}⚠️  Se creará un archivo vacío para demostración${NC}"
    cat > "$INSTANCES_FILE" <<EOF
@prefix rr: <http://wfrp.ia/ontologia/ia-sentimiento#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Archivo de instancias vacío para validación
EOF
fi

echo -e "${GREEN}✓${NC} Archivo de instancias: $INSTANCES_FILE"
echo ""

# Crear directorio de reportes
REPORT_DIR="${ONTO_DIR}/validation_reports"
mkdir -p "$REPORT_DIR"

TIMESTAMP=$(date +%Y%m%d_%H%M%S)
REPORT_HUMAN="${REPORT_DIR}/validation_${TIMESTAMP}_human.txt"
REPORT_TURTLE="${REPORT_DIR}/validation_${TIMESTAMP}_turtle.ttl"
REPORT_MD="${REPORT_DIR}/validation_${TIMESTAMP}_report.md"

echo -e "${BLUE}🔍 Ejecutando validación SHACL...${NC}"
echo ""

# Ejecutar pyshacl con formato human
echo -e "${YELLOW}[1/2] Generando reporte human-readable...${NC}"
pyshacl -s "$SHAPES" \
        -e "$CORE" \
        -e "$DOMAIN" \
        -e "$SENTIMENT" \
        -d "$INSTANCES_FILE" \
        -f human \
        -m > "$REPORT_HUMAN" || true

# Ejecutar pyshacl con formato turtle
echo -e "${YELLOW}[2/2] Generando reporte turtle (RDF)...${NC}"
pyshacl -s "$SHAPES" \
        -e "$CORE" \
        -e "$DOMAIN" \
        -e "$SENTIMENT" \
        -d "$INSTANCES_FILE" \
        -f turtle \
        -m > "$REPORT_TURTLE" || true

echo ""
echo -e "${GREEN}✓${NC} Validación completada"
echo ""

# Analizar resultados
VIOLATIONS=$(grep -c "Validation Result" "$REPORT_HUMAN" || echo "0")
CONFORMS=$(grep "Conforms: True" "$REPORT_HUMAN" && echo "true" || echo "false")

# Generar informe Markdown
cat > "$REPORT_MD" <<EOF
# Informe de Validación SHACL - RRO
**Fecha**: $(date +"%Y-%m-%d %H:%M:%S")  
**Instancias validadas**: \`$(basename "$INSTANCES_FILE")\`  
**Shapes**: \`rr-shapes.ttl\`

---

## 📊 Resumen Ejecutivo

| Métrica | Valor |
|---------|-------|
| **Conforms** | \`$CONFORMS\` |
| **Violaciones detectadas** | \`$VIOLATIONS\` |
| **Archivo SHACL** | \`$(basename "$SHAPES")\` |
| **Ontologías extra** | \`rr-core.ttl\`, \`rr-domain.ttl\`, \`rr-sentiment.ttl\` |

---

## 📝 Reporte Detallado (Human)

\`\`\`
$(cat "$REPORT_HUMAN")
\`\`\`

---

## 🔗 Archivos generados

- **Human-readable**: [\`$(basename "$REPORT_HUMAN")\`]($REPORT_HUMAN)
- **RDF Turtle**: [\`$(basename "$REPORT_TURTLE")\`]($REPORT_TURTLE)
- **Este informe**: [\`$(basename "$REPORT_MD")\`]($REPORT_MD)

---

## 🎯 Interpretación

EOF

# Agregar interpretación según resultados
if [ "$CONFORMS" = "true" ]; then
    cat >> "$REPORT_MD" <<EOF
### ✅ Validación EXITOSA

Todas las instancias cumplen con las restricciones SHACL definidas en la ontología.

**Acciones recomendadas**:
- ✓ Ontología lista para uso en producción
- ✓ Documentar casos de prueba exitosos
- ✓ Actualizar documentación de tesis

EOF
else
    cat >> "$REPORT_MD" <<EOF
### ⚠️ Violaciones detectadas

Se encontraron **$VIOLATIONS violación(es)** de las restricciones SHACL.

**Acciones recomendadas**:
1. Revisar el reporte detallado arriba
2. Clasificar violaciones por severidad (Violation vs Warning)
3. Corregir datos de instancias o ajustar shapes según corresponda
4. Re-ejecutar validación

**Severidades SHACL**:
- \`sh:Violation\`: Error crítico, debe corregirse
- \`sh:Warning\`: Advertencia, revisar pero no crítico
- \`sh:Info\`: Información, no requiere acción

EOF
fi

cat >> "$REPORT_MD" <<EOF
---

**Generado automáticamente** por \`validate_rro.sh\`  
**Revisar archivos TTL** antes de deployment
EOF

echo -e "${GREEN}✓${NC} Informe Markdown generado: ${BLUE}$REPORT_MD${NC}"
echo ""

# Mostrar resumen en consola
echo -e "${BLUE}╔════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║               RESULTADOS DE VALIDACIÓN                 ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════╝${NC}"
echo ""

if [ "$CONFORMS" = "true" ]; then
    echo -e "${GREEN}✅ ÉXITO: La ontología es válida (Conforms: True)${NC}"
else
    echo -e "${YELLOW}⚠️  ADVERTENCIA: Se detectaron $VIOLATIONS violación(es)${NC}"
fi

echo ""
echo -e "${BLUE}📁 Reportes generados en:${NC} $REPORT_DIR"
echo -e "   - Human: $(basename "$REPORT_HUMAN")"
echo -e "   - Turtle: $(basename "$REPORT_TURTLE")"
echo -e "   - Markdown: $(basename "$REPORT_MD")"
echo ""

# Mostrar primeras líneas del reporte
echo -e "${BLUE}🔍 Vista previa del reporte:${NC}"
echo -e "${YELLOW}─────────────────────────────────────────────────${NC}"
head -n 20 "$REPORT_HUMAN"
echo -e "${YELLOW}─────────────────────────────────────────────────${NC}"
echo ""

echo -e "${GREEN}✓${NC} Validación completada exitosamente"
echo -e "${BLUE}💡 Tip:${NC} Revisar el archivo Markdown para análisis detallado"
echo ""

# Código de salida
if [ "$CONFORMS" = "true" ]; then
    exit 0
else
    exit 1
fi
