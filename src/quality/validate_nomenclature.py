#!/usr/bin/env python3
"""
Validador de nomenclatura para notebooks y artifacts.

Este script valida que todos los archivos sigan el estándar de nomenclatura:
- Notebooks: {ENFOQUE}_{TIPO}_{LAYER}_{MODELO}_{SEQ}.ipynb
- Artifacts: {ENFOQUE}_{CATEGORIA}_{LAYER}_{NOMBRE}_{VERSION}.{EXT}

Uso:
    python -m src.quality.validate_nomenclature --type notebooks file1.ipynb file2.ipynb
    python -m src.quality.validate_nomenclature --type artifacts file1.joblib file2.json
    python -m src.quality.validate_nomenclature --type legacy file1.joblib
"""

import argparse
import re
import sys
from pathlib import Path
from typing import List, Optional, Tuple

# ============================================================================
# PATRONES DE NOMENCLATURA
# ============================================================================

# Valores válidos para cada componente
VALID_ENFOQUES = {"BSL", "ENR", "CMP", "GEN", "SUM", "EXP"}
VALID_TIPOS_NOTEBOOK = {"EDA", "ML", "DL", "VIZ", "TEST"}
VALID_LAYERS = {"slv", "gld", "brz"}
VALID_CATEGORIAS = {
    "model",
    "vec",
    "fe",
    "pipeline",
    "metric",
    "config",
    "split",
    "data",
    "viz",
    "checkpoint",
}
VALID_EXTENSIONS = {".joblib", ".json", ".npy", ".csv", ".pt", ".png", ".pkl", ".txt", ".md"}

# Patrones regex
NOTEBOOK_PATTERN = re.compile(
    r"^(?P<enfoque>BSL|ENR|CMP|GEN|SUM|EXP)_"
    r"(?P<tipo>EDA|ML|DL|VIZ|TEST)_"
    r"(?P<layer>slv|gld|brz)_"
    r"(?P<modelo>[a-z0-9_]+)_"
    r"(?P<seq>\d{2})\.ipynb$"
)

ARTIFACT_PATTERN = re.compile(
    r"^(?P<enfoque>BSL|ENR|CMP|GEN|SUM|EXP)_"
    r"(?P<categoria>model|vec|fe|pipeline|metric|config|split|data|viz|checkpoint)_"
    r"(?P<layer>slv|gld|brz)_"
    r"(?P<nombre>[a-z0-9_]+)_"
    r"(?P<version>v\d{2})"
    r"(?P<ext>\.[a-z]+)$"
)

# Patrones legacy (nombres antiguos a bloquear)
LEGACY_PATTERNS = [
    r"tfidf_vectorizer\.joblib",
    r"logreg_tfidf_baseline\.joblib",
    r"logistic_regression_baseline\.joblib",
    r"model_info\.json",
    r"metrics_baseline\.json",
    r"enriched_.*\.joblib",
    r"baseline_.*\.joblib",
    r".*_enriched\.(?:joblib|json)",
    r".*_baseline\.(?:joblib|json)",
]

# ============================================================================
# FUNCIONES DE VALIDACIÓN
# ============================================================================


def validate_notebook_name(filename: str) -> Tuple[bool, Optional[str]]:
    """
    Valida que el nombre de un notebook siga el estándar.

    Returns:
        (is_valid, error_message)
    """
    match = NOTEBOOK_PATTERN.match(filename)

    if not match:
        # Proveer mensaje de error específico
        if not filename.endswith(".ipynb"):
            return False, "Debe tener extensión .ipynb"

        parts = filename.replace(".ipynb", "").split("_")
        if len(parts) < 5:
            return False, "Formato incorrecto. Esperado: ENFOQUE_TIPO_LAYER_MODELO_SEQ.ipynb"

        enfoque, tipo, layer, *resto = parts[:4]

        if enfoque not in VALID_ENFOQUES:
            return False, f"ENFOQUE '{enfoque}' inválido. Debe ser uno de: {VALID_ENFOQUES}"
        if tipo not in VALID_TIPOS_NOTEBOOK:
            return False, f"TIPO '{tipo}' inválido. Debe ser uno de: {VALID_TIPOS_NOTEBOOK}"
        if layer not in VALID_LAYERS:
            return False, f"LAYER '{layer}' inválido. Debe ser uno de: {VALID_LAYERS}"

        return False, "Formato general incorrecto"

        # Validar componentes
    enfoque = match.group("enfoque")
    tipo = match.group("tipo")
    layer = match.group("layer")

    if enfoque not in VALID_ENFOQUES:
        return False, f"ENFOQUE '{enfoque}' no válido"
    if tipo not in VALID_TIPOS_NOTEBOOK:
        return False, f"TIPO '{tipo}' no válido"
    if layer not in VALID_LAYERS:
        return False, f"LAYER '{layer}' no válido"

    return True, None


def validate_artifact_name(filename: str) -> Tuple[bool, Optional[str]]:
    """
    Valida que el nombre de un artifact siga el estándar.

    Returns:
        (is_valid, error_message)
    """
    match = ARTIFACT_PATTERN.match(filename)

    if not match:
        # Proveer mensaje de error específico
        ext = Path(filename).suffix
        if ext not in VALID_EXTENSIONS:
            return False, f"Extensión '{ext}' no válida. Debe ser una de: {VALID_EXTENSIONS}"

        parts = filename.rsplit(".", 1)[0].split("_")
        if len(parts) < 5:
            return (
                False,
                "Formato incorrecto. Esperado: ENFOQUE_CATEGORIA_LAYER_NOMBRE_VERSION.ext",
            )

        enfoque, categoria, layer, *resto = parts[:4]

        if enfoque not in VALID_ENFOQUES:
            return False, f"ENFOQUE '{enfoque}' inválido. Debe ser uno de: {VALID_ENFOQUES}"
        if categoria not in VALID_CATEGORIAS:
            return False, f"CATEGORIA '{categoria}' inválida. Debe ser una de: {VALID_CATEGORIAS}"
        if layer not in VALID_LAYERS:
            return False, f"LAYER '{layer}' inválido. Debe ser uno de: {VALID_LAYERS}"

        return False, "Formato general incorrecto o VERSION faltante (debe ser v01, v02, etc.)"

    # Validar componentes
    enfoque = match.group("enfoque")
    categoria = match.group("categoria")
    layer = match.group("layer")
    ext = match.group("ext")

    if enfoque not in VALID_ENFOQUES:
        return False, f"ENFOQUE '{enfoque}' no válido"
    if categoria not in VALID_CATEGORIAS:
        return False, f"CATEGORIA '{categoria}' no válida"
    if layer not in VALID_LAYERS:
        return False, f"LAYER '{layer}' no válido"
    if ext not in VALID_EXTENSIONS:
        return False, f"Extensión '{ext}' no válida"

    return True, None


def is_legacy_name(filename: str) -> bool:
    """Verifica si un archivo usa nomenclatura legacy (antigua)."""
    for pattern in LEGACY_PATTERNS:
        if re.search(pattern, filename, re.IGNORECASE):
            return True
    return False


def validate_files(files: List[str], validation_type: str) -> int:
    """
    Valida una lista de archivos según el tipo.

    Returns:
        Número de archivos inválidos
    """
    invalid_count = 0

    for filepath in files:
        path = Path(filepath)
        filename = path.name

        # Validar según tipo
        if validation_type == "notebooks":
            is_valid, error = validate_notebook_name(filename)
            file_type = "Notebook"
        elif validation_type == "artifacts":
            is_valid, error = validate_artifact_name(filename)
            file_type = "Artifact"
        elif validation_type == "legacy":
            if is_legacy_name(filename):
                is_valid = False
                error = "Usa nomenclatura legacy (antigua). Debe seguir el estándar actual."
            else:
                is_valid = True
                error = None
            file_type = "Artifact"
        else:
            print(f"❌ Tipo de validación desconocido: {validation_type}")
            return 1

        # Reportar resultado
        if not is_valid:
            invalid_count += 1
            print(f"❌ {file_type} inválido: {filename}")
            print(f"   Razón: {error}")
            print(f"   Ruta: {filepath}")

            # Mostrar ejemplos de nomenclatura correcta
            if validation_type == "notebooks":
                print("   ✅ Ejemplo correcto: BSL_ML_gld_tfidf_lr_01.ipynb")
                print("   ✅ Ejemplo correcto: ENR_VIZ_gld_ontology_01.ipynb")
            elif validation_type == "artifacts":
                print("   ✅ Ejemplo correcto: BSL_model_gld_tfidf_lr_v01.joblib")
                print("   ✅ Ejemplo correcto: ENR_metric_gld_performance_v01.json")
            print()

    return invalid_count


# ============================================================================
# FUNCIÓN PRINCIPAL
# ============================================================================


def main():
    parser = argparse.ArgumentParser(
        description="Validar nomenclatura de notebooks y artifacts",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos:
  %(prog)s --type notebooks notebooks/BSL_ML_gld_tfidf_lr_01.ipynb
  %(prog)s --type artifacts artifacts/BSL_model_gld_tfidf_lr_v01.joblib
  %(prog)s --type legacy artifacts/tfidf_vectorizer.joblib
        """,
    )

    parser.add_argument(
        "--type",
        choices=["notebooks", "artifacts", "legacy"],
        required=True,
        help="Tipo de validación a realizar",
    )

    parser.add_argument("files", nargs="+", help="Archivos a validar")

    args = parser.parse_args()

    # Ejecutar validación
    print(f"🔍 Validando {len(args.files)} archivo(s) como '{args.type}'...\n")

    invalid_count = validate_files(args.files, args.type)

    # Resumen final
    print("=" * 70)
    if invalid_count == 0:
        print("✅ ÉXITO: Todos los archivos cumplen el estándar de nomenclatura")
        return 0
    else:
        print(f"❌ ERROR: {invalid_count} archivo(s) no cumplen el estándar")
        print("\n📖 Consulta la documentación en: README.md#nomenclatura-de-artifacts")
        return 1


if __name__ == "__main__":
    sys.exit(main())
