"""
Simple predictor wrapper used by the load balancer.
Exposes `predict_next_minute(features)` that returns an expected transaction count.
This wraps the existing `predict_load.predict` utility which loads a trained model.
"""
from .predict_load import predict
import os


class Predictor:
    def __init__(self, model_path=None):
        # model_path: path to joblib model; if None, predictor will be a no-op returning 0
        self.model_path = model_path

    def __call__(self, features):
        """
        Accepts a features dict; constructs a feature vector for the model.
        For backward compatibility if model missing returns 0.0
        """
        if not self.model_path or not os.path.exists(self.model_path):
            return 0.0

        # The training data expects columns like minute_of_day, is_salary_day, evening_peak, avg_amount
        # We try to extract those from `features` dict if present; otherwise fall back to zeros.
        minute = features.get("minute_of_day") if isinstance(features, dict) else None
        if minute is None and features.get("now"):
            try:
                import pandas as _pd
                dt = _pd.to_datetime(features.get("now"))
                minute = dt.hour * 60 + dt.minute
            except Exception:
                minute = 0
        minute = minute or 0
        is_salary = int(bool(features.get("is_salary_day", 0)))
        evening = int(bool(features.get("evening_peak", 0)))
        avg_amount = float(features.get("avg_amount", 0) or 0)

        feature_vec = [minute, is_salary, evening, avg_amount]
        preds = predict(self.model_path, feature_vec)
        return float(preds[0])
