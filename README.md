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

Full MNIST training is partially completed. I verified the official MNIST archive supplied for this assignment and completed the baseline and L1 = 0.001 for ten epochs each on Keras with PyTorch CPU. I have not evaluated the official test or selected a winner. I have completed three local smoke checks with a small separate digits fixture, exercising all 14 configurations with the full 1,399,510-parameter architecture. These checks validate code execution, model serialization and result generation, not MNIST accuracy.

My [partial development results](results/development_partial.json) report 99.44% training / 97.70% validation accuracy for the baseline and 94.81% training / 93.90% validation for L1 = 0.001. The L1 setting narrows the gap but reduces validation accuracy; this alone does not establish the best lambda. The remaining twelve configurations are pending. The lab imports the `results.json` produced by a real full MNIST run. I do not invent results or choose a winner before running the experiments.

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