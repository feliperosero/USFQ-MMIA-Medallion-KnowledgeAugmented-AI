#!/usr/bin/env bash
#
# Script para hacer commit de las correcciones RRO
# Ejecutar desde el directorio raíz del proyecto
#

set -e

echo "🔍 Verificando cambios en la ontología RRO..."
echo ""

# Cambiar al directorio del proyecto
cd "$(git rev-parse --show-toplevel)"

# Mostrar estado de archivos modificados
echo "📝 Archivos modificados:"
git status --short src/ontology/ontology_protege/

echo ""
echo "📋 Resumen de cambios:"
echo "  - 4 archivos TTL corregidos (rr-core, rr-domain, rr-sentiment, rr-shapes)"
echo "  - 4 archivos de documentación generados"
echo "  - 1 script de validación"
echo "  - 1 archivo de instancias de prueba"
echo ""

read -p "¿Deseas revisar el diff antes de continuar? (s/N): " -n 1 -r
echo
if [[ $REPLY =~ ^[Ss]$ ]]; then
    echo ""
    echo "📊 Mostrando diferencias..."
    git diff src/ontology/ontology_protege/*.ttl | head -200
    echo ""
    read -p "Presiona ENTER para continuar..."
fi

echo ""
echo "➕ Agregando archivos al staging area..."

# Agregar archivos TTL modificados
git add src/ontology/ontology_protege/rr-core.ttl
git add src/ontology/ontology_protege/rr-domain.ttl
git add src/ontology/ontology_protege/rr-sentiment.ttl
git add src/ontology/ontology_protege/rr-shapes.ttl

# Agregar documentación
git add src/ontology/ontology_protege/CHANGELOG_RRO_2025-10-28.md
git add src/ontology/ontology_protege/VALIDATION_GUIDE.md
git add src/ontology/ontology_protege/RESUMEN_EJECUTIVO.md

# Agregar script y casos de prueba
git add src/ontology/ontology_protege/validate_rro.sh
git add src/ontology/ontology_protege/instances_test.ttl

echo "✅ Archivos agregados al staging area"
echo ""

# Mostrar resumen de cambios
echo "📦 Archivos en staging:"
git status --short

echo ""
echo "💾 Creando commit..."

# Mensaje de commit multi-línea
git commit -m "fix(ontology): Aplicadas correcciones críticas RRO según informe 2025-10-28

Correcciones CRÍTICAS (5):
- Corregido ConceptScheme placeholder rrdom:TechSci → rrdom:ContextoCienciaTecnologia
- Agregado skos:inScheme a rrdom:Contexto y rrdom:TecnologiaIA
- Agregadas validaciones obligatorias rr:publicadoPor y rr:enSubreddit

Mejoras RECOMENDADAS (8):
- Eliminado punning de rrsent:Positivo/Neutro/Negativo
- Agregada clave única owl:hasKey(rr:identificador) a rr:Post
- Agregado patrón regex ^[0-9a-z]+$ para identificadores
- Cambiado severity de rr:longitudTexto a sh:Warning
- Agregado constraint SPARQL para consistencia etiqueta/probabilidades

Validación SHACL:
- Status: ✅ Conforms: True
- Violaciones: 0
- Warnings: 0

Archivos modificados:
- rr-core.ttl (punning + hasKey)
- rr-domain.ttl (inScheme)
- rr-sentiment.ttl (punning)
- rr-shapes.ttl (ConceptScheme + validaciones + constraints)

Documentación generada:
- CHANGELOG_RRO_2025-10-28.md
- VALIDATION_GUIDE.md
- RESUMEN_EJECUTIVO.md
- validate_rro.sh (script automatizado)
- instances_test.ttl (casos de prueba)

Ref: Informe de validación ontológica 2025-10-28
Co-authored-by: GitHub Copilot <noreply@github.com>"

echo ""
echo "✅ Commit creado exitosamente"
echo ""

# Mostrar información del commit
echo "📝 Detalles del commit:"
git log -1 --stat

echo ""
echo "🚀 Siguiente paso:"
echo "   git push origin develop"
echo ""
echo "💡 Tip: Revisar el commit antes de hacer push:"
echo "   git show HEAD"
echo ""
