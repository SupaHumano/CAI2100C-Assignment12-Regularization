# Dataset source
MNIST is acquired by `keras.datasets.mnist.load_data()` from the Keras dataset distribution, or from an authorized local `mnist.npz`. The original assignment ZIP does not include the actual dataset. The notebook checks the expected 60,000/10,000 image shapes and label domain, but does not claim byte-level identity for an arbitrary local file.

- https://keras.io/api/datasets/mnist/
- https://www.tensorflow.org/api_docs/python/tf/keras/datasets/mnist/load_data

No MNIST images or instructor materials are redistributed. Network access was unavailable during local validation.
