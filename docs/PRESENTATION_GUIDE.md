# My oral presentation & Q&A

Juan Luna Santibanez · Professor Beth Muturi

First-person review notes. The measured MNIST run is complete. Confirm actual group contributions and course AI-use rules.

### 1. What is overfitting?

I call it overfitting when a model learns training-specific patterns that do not generalize well to unseen data.

### 2. What is underfitting?

I look for weak performance on both training and validation because the model has not learned enough useful structure.

### 3. Why MNIST?

I use the standard 60,000 training and 10,000 test images to compare digit classification under controlled conditions.

### 4. Why flatten the images?

I use the five-layer Dense network in the classroom demonstration, so each 28 by 28 image becomes a vector of 784 values.

### 5. Why normalize?

I divide the grayscale intensity by 255 so inputs lie between zero and one.

### 6. Why one-hot encoding?

I represent each digit by a ten-element target vector for categorical cross-entropy.

### 7. Why five hidden layers?

I retain the instructor’s baseline of five 500-unit Dense layers to isolate the regularization effect.

### 8. Why ReLU?

I use a nonlinear activation to learn complex patterns and keep the classroom architecture.

### 9. What does softmax do?

I obtain ten nonnegative class probabilities summing to one.

### 10. What is L1?

I add lambda times the sum of absolute hidden-layer kernel weights to the objective. It can encourage sparsity.

### 11. What is L2?

I add lambda times the sum of squared hidden-layer kernel weights to the objective. It penalizes larger weights.

### 12. Which lambda values do I compare?

I compare 0.001, 0.01, 0.1, 1 and 10 separately for each method.

### 13. Why not assume larger lambda is better?

I expect excessive penalties to reduce learning capacity. I use measured validation performance rather than choosing in advance.

### 14. What is dropout?

I randomly deactivate a fraction of units in each hidden layer during training. Dropout is disabled at inference.

### 15. Which dropout rates do I compare?

I compare 0.35, 0.45 and 0.50 after each hidden Dense layer.

### 16. Why use a baseline?

I need the same architecture without regularization to measure what changes.

### 17. What is the train/validation/test split?

I reserve 6,000 of the 60,000 training images for validation, use 54,000 for fitting and retain the official 10,000 test images.

### 18. Why not choose the model on test accuracy?

I freeze model selection on validation before calculating test results, reducing the risk of tuning to the test.

### 19. What is the generalization gap?

I subtract validation or test accuracy from inference-mode training accuracy. A small gap can still indicate underfitting.

### 20. Why use inference-mode train accuracy?

I disable dropout for train evaluation so I compare training and validation under the same inference conditions.

### 21. Why report predictive cross-entropy separately?

I distinguish classification error from the total objective, which includes a penalty in L1 and L2.

### 22. What is my best setting?

I select L1 = 0.001, L2 = 0.001 and Dropout = 0.35 by validation. Dropout 0.35 is my overall choice: 97.90% validation and 97.90% official test accuracy. Dropout 0.45 has slightly higher test accuracy, but I do not choose after seeing the test.

### 23. Why keep a fixed epoch budget?

I train every setting for ten epochs to compare under the same computational conditions.

### 24. What is early stopping?

I stop training when a monitored development metric no longer improves. I use an integer patience and keep it outside the required fixed-budget comparison.

### 25. What is data augmentation?

I transform training images to create plausible variants. I do not augment validation or test and keep it separate from the required tasks.

### 26. What did the local test establish?

I exercised all 14 configurations twice with a small non-MNIST fixture. That demonstrates workflow execution, not MNIST accuracy.

### 27. How do I reproduce the assignment?

I open my course notebook, use the full MNIST data, run all cells and inspect the generated comparison and figures.

### 28. What are the deployment limitations?

I classify normalized cropped digits, not arbitrary documents. I need independent data and error monitoring before deploying OCR.
