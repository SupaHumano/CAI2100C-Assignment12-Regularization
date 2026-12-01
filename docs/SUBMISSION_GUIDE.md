# Submission guide — Assignment 12

1. [Open the complete notebook in Google Colab](https://colab.research.google.com/github/SupaHumano/CAI2100C-Assignment12-Regularization/blob/main/academic/Assignment_12_Course_Submission.ipynb). Choose GPU if available.
2. Select Runtime > Run all. It downloads MNIST via Keras; if network fails, supply authorized mnist.npz and set MNIST_NPZ before the acquisition cell.
3. Watch progress: 14 models × 10 epochs. Download the notebook with outputs and assignment12_runs/<timestamp>/results.json, comparison.csv, graphs and optional checkpoints. Colab runtime files are temporary.
4. Open the interactive lab and import real results.json. The portfolio shows a pending state until full-run results are loaded.
5. Confirm group names and contributions and the course AI-use rules. Share the executed notebook according to Canvas instructions. The exact destination is not specified in the supplied slides.

The private archive retains original instructor files. Hosted Colab execution and Canvas submission remain unverified.

## Final acceptance
The last code cell creates `Assignment12_MNIST_Evidence.zip` with the actual data arrays, results, CSVs, histories, five figures and SHA-256 checksums; in Colab it requests a download. Download the executed `.ipynb` separately. Validate results with `python tests/validate_results.py path/to/results.json`. These checks verify internal consistency, not independent execution or the source authenticity. Do not submit before the full run finishes. No dataset or results are available from local smoke tests.
