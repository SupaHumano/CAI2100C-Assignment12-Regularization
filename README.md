<div align="center">

# Overfitting and Underfitting | Assignment 12

### Miami Dade College | CAI2100C-2267-6908 | Machine Learning Foundations

**Juan Luna Santibanez**  
**Professor Beth Muturi**  
**Deep Learning · Regularization · 2026**

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-Deep_Learning-D00000?logo=keras)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter)
![Course](https://img.shields.io/badge/CAI2100C-Assignment_12-173B69)

**Learn the digits. Control the fit. Measure the difference.**

[**Open in Google Colab**](https://colab.research.google.com/github/SupaHumano/CAI2100C-Assignment12-Regularization/blob/main/academic/Assignment_12_Course_Submission.ipynb) · [**Course Notebook**](academic/Assignment_12_Course_Submission.ipynb) · [**Interactive Lab**](https://supahumano.github.io/CAI2100C-Assignment12-Regularization/) · [**My Q&A**](docs/PRESENTATION_GUIDE.md)

</div>

![Original neural network illustration](assets/hero.svg)

---

## Overview

I investigate how regularization affects a handwritten digit classifier using MNIST. I compare L1, L2 and dropout against the same five-hidden-layer reference network.

## Course requirements

I implement the two tasks from Assignment 12: five lambda values for L1, five for L2 and three dropout rates. I report train and test accuracy, explain the observations and choose the best settings using validation data before reporting the official test. The assignment calls for a group presentation of 5–10 minutes; actual contributions and the course AI-use rules must be confirmed.

![Six-stage workflow](assets/workflow.svg)

| Approach | Settings |
|---|---|
| Baseline | No penalty |
| L1 | 0.001, 0.01, 0.1, 1, 10 |
| L2 | 0.001, 0.01, 0.1, 1, 10 |
| Dropout | 0.35, 0.45, 0.50 |

## My results

I completed all 14 configurations (140 epochs) on the verified official MNIST dataset using Keras 3.13.2 with PyTorch CPU. I selected my winners on validation before evaluating all 10,000 official test images.

| Method | Value | Train | Validation | Official test |
|---|---:|---:|---:|---:|
| Baseline | 0 | 99.44% | 97.70% | 97.78% |
| L1 | 0.001 | 94.81% | 93.90% | 94.34% |
| L1 | 0.01 | 11.24% | 11.23% | 11.35% |
| L1 | 0.1 | 11.24% | 11.23% | 11.35% |
| L1 | 1 | 11.24% | 11.23% | 11.35% |
| L1 | 10 | 11.24% | 11.23% | 11.35% |
| L2 | 0.001 | 98.47% | 97.17% | 97.44% |
| L2 | 0.01 | 96.30% | 95.50% | 95.78% |
| L2 | 0.1 | 11.24% | 11.23% | 11.35% |
| L2 | 1 | 11.24% | 11.23% | 11.35% |
| L2 | 10 | 11.24% | 11.23% | 11.35% |
| Dropout | 0.35 | 99.27% | 97.90% | 97.90% |
| Dropout | 0.45 | 98.99% | 97.68% | 97.94% |
| Dropout | 0.5 | 98.77% | 97.43% | 97.46% |

**My selected settings:** L1 = 0.001, L2 = 0.001, Dropout = 0.35. My overall selection is Dropout 0.35 (97.90% validation and 97.90% test). I evaluated all 14 saved models a second time by executing the entire notebook in replay mode; test accuracy and macro F1 matched exactly.

[Final experimental report](docs/FINAL_RESULTS.md) · [Public aggregate results](results/results.json) · [Acceptance report](docs/FINAL_ACCEPTANCE.md)

The public laboratory automatically loads the aggregate evidence. Full histories, original MNIST archive, instructor materials, executed notebook and model files are retained in the private academic package. The original class notebook specifies TensorFlow; my measured local run uses Keras with PyTorch CPU. The public Colab notebook defaults to TensorFlow when available. Hosted Colab and Pages rendering have not been independently verified.

## Run my notebook

Open [my complete course notebook in Google Colab](https://colab.research.google.com/github/SupaHumano/CAI2100C-Assignment12-Regularization/blob/main/academic/Assignment_12_Course_Submission.ipynb), select GPU if available and choose Runtime → Run all. The default checks the official Keras NPZ in local storage, then tries Google Storage, the historical Amazon S3 endpoint and a GitHub mirror. Each candidate must match the exact Keras SHA-256. I use all 60,000 training and 10,000 test images. If network access fails, [download the original archive](https://storage.googleapis.com/tensorflow/tf-keras-datasets/mnist.npz) and upload it as /content/mnist.npz in Colab. The official dataset was not bundled in the original assignment ZIP. See [submission guide](docs/SUBMISSION_GUIDE.md).

The complete notebook is published in this repository. I can optionally persist checkpoints to Google Drive and resume completed configurations after an interruption; see the submission guide. I do not mix runtime backends or Keras versions in a resumed experiment. [Open it directly in Colab](https://colab.research.google.com/github/SupaHumano/CAI2100C-Assignment12-Regularization/blob/main/academic/Assignment_12_Course_Submission.ipynb). Hosted execution and GitHub Pages deployment remain unverified. My notebook now exports the actual MNIST dataset, five plots, comparison tables, training histories and SHA-256 checksums after all fourteen experiments complete. The evidence ZIP excludes checkpoints; I retain those separately. I can run `python tests/validate_results.py path/to/results.json` to check the structure and arithmetic of the results.

## Documentation

[Methodology](docs/METHODOLOGY.md) · [Requirements](docs/REQUIREMENTS.md) · [28 questions and answers](docs/PRESENTATION_GUIDE.md) · [Audit](tests/audit.json) · [Oral presentation](docs/ORAL_PRESENTATION.md) · [Dataset source](docs/DATA_SOURCE.md)

## References

- [MNIST](https://keras.io/api/datasets/mnist/)
- [Keras regularizers](https://keras.io/api/layers/regularizers/)
- [Keras dropout](https://keras.io/api/layers/regularization_layers/dropout/)

---

<div align="center">

**Juan Luna Santibanez**  
Miami Dade College | Machine Learning Foundations

*Explore. Measure. Generalize. Explain.*

</div>