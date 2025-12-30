"""
Train a simple regression model on sample traffic data.
This is intentionally small and easy to run for examples/tests.
"""
import os
import pandas as pd
from sklearn.linear_model import LinearRegression
from .model_utils import save_model


def train(csv_path, model_path, feature_cols=None, target_col="transactions"):
	"""
	Train a linear regression model from `csv_path` and save to `model_path`.
	Default features are minute_of_day, is_salary_day, evening_peak, avg_amount
	and target is `transactions` (per-minute total).
	"""
	df = pd.read_csv(csv_path)
	if feature_cols is None:
		feature_cols = ["minute_of_day", "is_salary_day", "evening_peak", "avg_amount"]
	X = df[feature_cols].values
	y = df[target_col].values
	model = LinearRegression()
	model.fit(X, y)
	save_model(model, model_path)
	return model


if __name__ == "__main__":
	import argparse

	p = argparse.ArgumentParser()
	p.add_argument("csv")
	p.add_argument("model_path")
	args = p.parse_args()
	train(args.csv, args.model_path)

