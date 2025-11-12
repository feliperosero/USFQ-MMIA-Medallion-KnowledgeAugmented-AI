# SetFit BSL v04 - Resumen Ejecutivo

## 📊 Resultados Clave

| Métrica | Valor | Comparación |
|---------|-------|-------------|
| **F1-Macro** | **0.5497** | +4.71% vs original |
| **Accuracy** | **0.6161** | +8.15% vs original |
| **Gap vs ML** | **-0.0043** | Solo -0.77% por debajo |
| **Tiempo** | **192.4s** | ~3.2 minutos |

## 🎯 Logros

1. ✅ **Optimización exitosa** de SetFit mediante ajuste manual de hiperparámetros
2. ✅ **Reducción drástica del gap** con ML baseline de -5.2% a **-0.77%**
3. ✅ **Mejora consistente** en clases neutral (+8%) y positivo (+11%)
4. ✅ **Balance eficiencia-rendimiento**: 192s de entrenamiento para 99.23% del rendimiento ML

## ⚙️ Configuración Óptima

```python
num_epochs = 2                    # Duplicar épocas
batch_size = 32                   # Batch más grande
num_iterations = 20               # Mantener
head_params = {
    'max_iter': 200,              # Mayor convergencia
    'solver': 'newton-cg'         # Solver robusto
}
```

## 📈 F1 por Clase

| Clase | Original | Optimizado | Δ |
|-------|----------|------------|---|
| negativo | 0.3944 | 0.3544 | -10.1% |
| neutral | 0.5390 | **0.5824** | +8.0% |
| positivo | 0.6416 | **0.7124** | +11.0% |

## 🔍 Comparación Modelos

```
ML Baseline:        0.5540  ■■■■■■■■■■■■■■■■■■■■ 100.0%
SetFit Optimizado:  0.5497  ■■■■■■■■■■■■■■■■■■■  99.2%  ← ESTE
SetFit Original:    0.5250  ■■■■■■■■■■■■■■■■■■   94.8%
```

## 💡 Lecciones Aprendidas

1. **Optimización manual > HPO**: 20 trials de Optuna (81 min) no superaron el ajuste manual
2. **Few-shot power**: Con solo 968 muestras, SetFit alcanzó performance casi igual a ML
3. **Trade-off aceptable**: +35s de entrenamiento por +4.71% F1
4. **Clase negativa**: Requiere más datos o features específicas (negaciones, sarcasmo)

## 🚀 Recomendaciones

### Uso Inmediato
✅ **USAR** SetFit optimizado para:
- Aplicaciones donde ~99% del rendimiento ML es suficiente
- Escenarios con datos limitados (few-shot)
- Necesidad de embeddings interpretables
- Transfer learning a nuevos dominios

### Mejora Futura
🔄 **EXPLORAR**:
1. BERT multilingüe full fine-tuning (potencial +2-3% F1)
2. Ensemble SetFit + ML tradicional
3. Data augmentation para clase negativa
4. Features lingüísticas (negaciones, intensificadores)

## 📦 Artifacts

```
artifacts/BSL/
├── models/setfit_model_optimized/     # Modelo listo para producción
└── metrics/BSL_metric_gld_setfit_v04_optimized.json  # Métricas completas
```

## 🎓 Conclusión

**SetFit optimizado demostró ser una alternativa viable a modelos ML tradicionales**, alcanzando el **99.23% de su rendimiento** con las ventajas adicionales de:
- Embeddings semánticos de alta calidad
- Transferibilidad a otros idiomas/dominios
- Inferencia rápida (~2-3ms por texto)

Para este dataset específico, **la diferencia de -0.77% vs ML es prácticamente insignificante**, haciendo de SetFit una excelente opción para producción.

---

**Fecha**: 2025-11-10  
**Autor**: Felipe Rosero  
**Versión**: BSL_DL_gld_setfit_04 (Optimizada)
