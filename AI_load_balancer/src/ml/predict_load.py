"""
Load a trained model and predict expected load.
"""
from .model_utils import load_model
import numpy as np


def predict(model_path, features):
	"""
	Predict expected load.
	`features` can be a list or 1D array for a single sample, or 2D for multiple.
	Returns numpy array of predictions.
	"""
	model = load_model(model_path)
	arr = np.array(features)
	if arr.ndim == 1:
		arr = arr.reshape(1, -1)
	preds = model.predict(arr)
	return preds

