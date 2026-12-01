# Final acceptance

# My final experimental results

Juan Luna Santibanez · Professor Beth Muturi · Miami Dade College

I compare all 14 configurations using the same five 500-unit hidden layers, verified 70,000-image MNIST, 54,000 training, 6,000 validation, 10,000 test, Adam, seed 128, batch 128 and ten epochs each. I froze validation selection before test. Keras 3.13.2 / PyTorch CPU.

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

I select L1 = 0.001, L2 = 0.001 and Dropout = 0.35. Dropout 0.35 wins overall (97.90% validation, 97.90% test, 97.89% test macro F1). Dropout 0.45 has 97.94% test accuracy but is not selected after seeing the test. Seven high-penalty configurations predict digit 1 for all 6,000 validation images; their small gaps reflect underfitting, not useful generalization.

I re-executed all 13 code cells using verified saved checkpoints; both evaluations matched exactly in test accuracy and macro F1 for all models. Fresh training can vary. The original notebook specifies TensorFlow, but my recorded local run uses PyTorch backend. Colab defaults to TensorFlow when available; hosted execution and Pages rendering remain unverified.

The exact public HTML was tested locally in desktop and mobile Chromium with actual aggregate data; 14 rows, five filters, all 28 Q&A, valid import and rejection of invalid input passed. Remote Pages and Colab were not reachable; no hosted certification. See tests/final_acceptance.json.
