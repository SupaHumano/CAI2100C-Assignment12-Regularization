"""Offline engineering smoke test. Does not measure MNIST performance."""
import os, json, tempfile
from pathlib import Path
import nbformat
os.environ.setdefault("KERAS_BACKEND","torch")
os.environ.setdefault("MPLBACKEND","Agg")
import numpy as np
from sklearn.datasets import load_digits
from PIL import Image
import keras
ROOT=Path(__file__).resolve().parents[1]
nb=nbformat.read(ROOT/"academic/Assignment_12_Course_Submission.ipynb",as_version=4)
cells=[c.source for c in nb.cells if c.cell_type=="code"]
assert len(cells)==13
for s in cells: compile(s,"<notebook>","exec")
ds=load_digits()
x=np.stack([np.asarray(Image.fromarray(np.uint8(a*255/16)).resize((28,28))) for a in ds.images[:180]])
y=ds.target[:180]
print("ENGINEERING SMOKE ONLY: resized scikit-learn digits, not MNIST.")
old=os.getcwd()
with tempfile.TemporaryDirectory() as d:
    os.chdir(d)
    try:
        env={}
        exec(cells[0],env)
        env.update(EPOCHS=1,BATCH_SIZE=128,DATASET="SMOKE_ONLY_SKLEARN_DIGITS_NOT_MNIST",
                   X_dev=x[:100].reshape(100,784).astype("float32")/255,
                   X_val=x[100:140].reshape(40,784).astype("float32")/255,
                   X_test=x[140:180].reshape(40,784).astype("float32")/255,
                   y_dev=y[:100],y_val=y[100:140],y_test=y[140:180])
        env["Y_dev"]=keras.utils.to_categorical(env["y_dev"],10)
        env["Y_val"]=keras.utils.to_categorical(env["y_val"],10)
        for s in cells[3:]: exec(s,env)
        payload=json.loads((env["run_dir"]/"results.json").read_text())
        assert len(payload["models"])==14
        assert all(r["parameters"]==1399510 for r in payload["models"])
        assert len(list(env["run_dir"].glob("*.keras")))==14
        assert len(list(env["run_dir"].glob("*.png")))==5
        print("PASS: all 14 configurations; local fixture, not MNIST.")
    finally:
        os.chdir(old)
