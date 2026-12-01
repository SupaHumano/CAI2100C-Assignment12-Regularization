# Assignment 12 — Requirements traceability

| Source | Requirement | Implementation |
|---|---|---|
| Slides 2–3 | Group work; Jupyter solutions; 5–10 min presentation; working code, correct results, explanation | Course notebook; presentation guide; full local run completed |
| Slide 4; notebook Task 1 | L1 and L2 at 0.001, 0.01, 0.1, 1, 10; observations and best lambda | Ten independent configurations; per-setting observations and validation-ranked winner for each family |
| Slide 5; notebook Task 2 | Dropout 0.35, 0.45, 0.50; train/test accuracy, observations and best rate | Three independent configurations; train/validation/test tables and validation selection |
| Notebook demo | 5 × 500 Dense, ReLU, softmax, Adam, categorical cross-entropy, 10 epochs, 128 batch | Preserved settings, modern Keras API |
| Additional rigor | Fair validation and reproducibility | Same seed, initializers, data, epochs; test evaluated after selection |

The full official MNIST run has completed locally: all 14 configurations, ten epochs each, all official test results and observations. The executed notebook and full evidence are in the private package. Confirm actual group contributions and course rules; hosted execution remains unverified.
