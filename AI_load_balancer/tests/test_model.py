import os
import tempfile
import pytest
import pandas as pd
import numpy as np

from ml.model_utils import save_model, load_model
from ml.predict_load import predict as predict_load


def test_save_and_load():
    """Test that we can save and load a dummy model."""
    from sklearn.linear_model import LinearRegression

    model = LinearRegression()
    model.fit(np.array([[1, 2], [3, 4]]), np.array([1, 2]))

    with tempfile.TemporaryDirectory() as tmpdir:
        path = os.path.join(tmpdir, "test.pkl")
        save_model(model, path)
        loaded = load_model(path)
        preds = loaded.predict([[1, 2]])
        assert len(preds) == 1


def test_predict():
    """Test prediction with a simple model."""
    from sklearn.linear_model import LinearRegression

    model = LinearRegression()
    model.fit(np.array([[1, 2], [3, 4]]), np.array([1, 2]))

    with tempfile.TemporaryDirectory() as tmpdir:
        path = os.path.join(tmpdir, "test.pkl")
        from ml.model_utils import save_model

        save_model(model, path)
        preds = predict_load(path, [[1, 2]])
        assert preds.shape == (1,)
