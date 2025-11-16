"""
Módulo de modelos de Deep Learning para análisis de sentimiento.

Este paquete contiene implementaciones de modelos basados en Transformers
(XLM-RoBERTa, BERT, etc.) tanto en versión baseline como enriquecida con ontología.
"""

from .xlmroberta_base import XLMRobertaClassifier
from .xlmroberta_enriched import XLMRobertaEnrichedClassifier

__all__ = [
    "XLMRobertaClassifier",
    "XLMRobertaEnrichedClassifier",
]
