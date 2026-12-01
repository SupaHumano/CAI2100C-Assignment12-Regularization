# My MNIST source recovery and comparative research

I require the exact official Keras NPZ, SHA-256 `731c5ac602752760c8e48fbffcf8c3b850d9dc2a2aedcf2cc48468fc17b673d1`. I try a verified local/cache copy first, then these three URLs. A mirror is accepted only if its bytes match the official digest. I keep the actual input archive in my private evidence ZIP. I reject unknown archives rather than silently substituting another dataset.

- https://storage.googleapis.com/tensorflow/tf-keras-datasets/mnist.npz
- https://s3.amazonaws.com/img-datasets/mnist.npz
- https://raw.githubusercontent.com/zionfuo/keras-datasets/main/mnist.npz

Other formats, not automatically used: https://huggingface.co/datasets/ylecun/mnist and https://github.com/tensorflow/datasets/blob/master/docs/catalog/mnist.md.

## Comparable work (methodology, not imported scores)
- Charles University: https://ufal.mff.cuni.cz/courses/npfl114/2122-summer — MNIST regularization exercise, different architecture and settings.
- TensorFlow: https://www.tensorflow.org/tutorials/keras/overfit_and_underfit — methodological comparison of capacity, L2 and dropout, different dataset.
- https://github.com/Abhi-Marshall/mnist-cnn-regularization-comparison — CNN regularization; different architecture.
- https://github.com/anishmuthali/MNIST — ANN and regularized ANN comparisons; different configurations.
- https://stackoverflow.com/questions/40690203/how-can-i-import-the-mnist-dataset-that-has-been-manually-downloaded — manual NPZ/cache workaround.

My assignment retains the instructor's 14 settings, 5 × 500 Dense architecture, 10 epochs, batch 128 and validation-first selection. External scores are not my measured outcomes.

All three candidate URLs previously failed to resolve locally. The supplied official NPZ has now been verified byte-for-byte against the expected SHA-256, and two full ten-epoch MNIST development runs have completed. Twelve configurations and all official test evaluations remain pending. Hosted execution remains unverified.
