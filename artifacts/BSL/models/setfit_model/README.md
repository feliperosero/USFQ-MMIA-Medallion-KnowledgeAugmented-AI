---
tags:
- setfit
- sentence-transformers
- text-classification
- generated_from_setfit_trainer
widget:
- text: i know people say not to use ai to study math and science, but i have found
    it more helpful than just being completely in the dark when i need a quick explanation.
    it's so confusing to stay up to date with how fast things are changing. if anyone
    could give advice on what model is best right now and how i can stay up to date
    in the future, that would be very helpful.
- text: water use figures unveiled for controversial new mexico data center
- text: 'he buscado información, incluso en chatgpt, y este indica que no fue un robo,
    pero que los ecuatorianos lo perciben así porque sienten que perdieron territorio
    en circunstancias injustas: tras una guerra desigual y un tratado firmado bajo
    presión. aunque legalmente se resolvió el conflicto, esa percepción de pérdida
    histórica sigue viva en el imaginario colectivo de ecuador.'
- text: 'podcast episode: separating ai hope from ai hype'
- text: oh god, philips hue now lets you turn your lights into surveillance bulbs
    | what's next? a smart bulb that's also a security camera? oh, wait, wyze already
    did that.
metrics:
- accuracy
pipeline_tag: text-classification
library_name: setfit
inference: true
base_model: sentence-transformers/paraphrase-multilingual-mpnet-base-v2
---

# SetFit with sentence-transformers/paraphrase-multilingual-mpnet-base-v2

This is a [SetFit](https://github.com/huggingface/setfit) model that can be used for Text Classification. This SetFit model uses [sentence-transformers/paraphrase-multilingual-mpnet-base-v2](https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2) as the Sentence Transformer embedding model. A [LogisticRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html) instance is used for classification.

The model has been trained using an efficient few-shot learning technique that involves:

1. Fine-tuning a [Sentence Transformer](https://www.sbert.net) with contrastive learning.
2. Training a classification head with features from the fine-tuned Sentence Transformer.

## Model Details

### Model Description
- **Model Type:** SetFit
- **Sentence Transformer body:** [sentence-transformers/paraphrase-multilingual-mpnet-base-v2](https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2)
- **Classification head:** a [LogisticRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html) instance
- **Maximum Sequence Length:** 128 tokens
- **Number of Classes:** 3 classes
<!-- - **Training Dataset:** [Unknown](https://huggingface.co/datasets/unknown) -->
<!-- - **Language:** Unknown -->
<!-- - **License:** Unknown -->

### Model Sources

- **Repository:** [SetFit on GitHub](https://github.com/huggingface/setfit)
- **Paper:** [Efficient Few-Shot Learning Without Prompts](https://arxiv.org/abs/2209.11055)
- **Blogpost:** [SetFit: Efficient Few-Shot Learning Without Prompts](https://huggingface.co/blog/setfit)

### Model Labels
| Label    | Examples                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|:---------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| neutral  | <ul><li>'smart glasses help train general-purpose robots'</li><li>'y combinator-backed rulebase wants to be the ai coworker for fintech | techcrunch'</li><li>'ai is quietly taking over the british government'</li></ul>                                                                                                                                                                                                                                                                                                                                                                                                           |
| positivo | <ul><li>'my company is offering a free website in exchange for a small footer link to our business on bottom of a website. as a disclosure: - 10 page max (anything more will be billed) - no custom graphics - mobile friendly basic design - must be a business that aligns with what we do (payment processing) - wordpress or static - only 1 revision allowed. anything extra will be charged. great for startups! if interested, dm me'</li><li>"you've probably been duped by ai on a dating app – but not the way you think | opinion"</li><li>'us tech and finance giants to join trump on second uk state visit'</li></ul> |
| negativo | <ul><li>'using generative ai, researchers design compounds that can kill drug-resistant bacteria'</li><li>'anthropic judge rejects $1.5 billion ai copyright settlement (1)'</li><li>"ukrainian 'cyber revenge' hack disrupts russian election systems, hur source claims"</li></ul>                                                                                                                                                                                                                                                                                                                                                 |

## Uses

### Direct Use for Inference

First install the SetFit library:

```bash
pip install setfit
```

Then you can load this model and run inference.

```python
from setfit import SetFitModel

# Download from the 🤗 Hub
model = SetFitModel.from_pretrained("setfit_model_id")
# Run inference
preds = model("podcast episode: separating ai hope from ai hype")
```

<!--
### Downstream Use

*List how someone could finetune this model on their own dataset.*
-->

<!--
### Out-of-Scope Use

*List how the model may foreseeably be misused and address what users ought not to do with the model.*
-->

<!--
## Bias, Risks and Limitations

*What are the known or foreseeable issues stemming from this model? You could also flag here known failure cases or weaknesses of the model.*
-->

<!--
### Recommendations

*What are recommendations with respect to the foreseeable issues? For example, filtering explicit content.*
-->

## Training Details

### Training Set Metrics
| Training set | Min | Median  | Max  |
|:-------------|:----|:--------|:-----|
| Word count   | 1   | 60.6736 | 2427 |

| Label    | Training Sample Count |
|:---------|:----------------------|
| negativo | 145                   |
| neutral  | 337                   |
| positivo | 486                   |

### Training Hyperparameters
- batch_size: (16, 16)
- num_epochs: (1, 1)
- max_steps: -1
- sampling_strategy: oversampling
- num_iterations: 20
- body_learning_rate: (2e-05, 2e-05)
- head_learning_rate: 2e-05
- loss: CosineSimilarityLoss
- distance_metric: cosine_distance
- margin: 0.25
- end_to_end: False
- use_amp: False
- warmup_proportion: 0.1
- l2_weight: 0.01
- seed: 42
- eval_max_steps: -1
- load_best_model_at_end: False

### Training Results
| Epoch  | Step | Training Loss | Validation Loss |
|:------:|:----:|:-------------:|:---------------:|
| 0.0033 | 1    | 0.3415        | -               |
| 0.1650 | 50   | 0.2753        | -               |
| 0.3300 | 100  | 0.2354        | -               |
| 0.4950 | 150  | 0.2068        | -               |
| 0.6601 | 200  | 0.1444        | -               |
| 0.8251 | 250  | 0.0763        | -               |
| 0.9901 | 300  | 0.0476        | -               |

### Framework Versions
- Python: 3.12.3
- SetFit: 1.1.3
- Sentence Transformers: 5.1.2
- Transformers: 4.57.1
- PyTorch: 2.9.0+cu128
- Datasets: 4.4.1
- Tokenizers: 0.22.1

## Citation

### BibTeX
```bibtex
@article{https://doi.org/10.48550/arxiv.2209.11055,
    doi = {10.48550/ARXIV.2209.11055},
    url = {https://arxiv.org/abs/2209.11055},
    author = {Tunstall, Lewis and Reimers, Nils and Jo, Unso Eun Seo and Bates, Luke and Korat, Daniel and Wasserblat, Moshe and Pereg, Oren},
    keywords = {Computation and Language (cs.CL), FOS: Computer and information sciences, FOS: Computer and information sciences},
    title = {Efficient Few-Shot Learning Without Prompts},
    publisher = {arXiv},
    year = {2022},
    copyright = {Creative Commons Attribution 4.0 International}
}
```

<!--
## Glossary

*Clearly define terms in order to be accessible across audiences.*
-->

<!--
## Model Card Authors

*Lists the people who create the model card, providing recognition and accountability for the detailed work that goes into its construction.*
-->

<!--
## Model Card Contact

*Provides a way for people who have updates to the Model Card, suggestions, or questions, to contact the Model Card authors.*
-->