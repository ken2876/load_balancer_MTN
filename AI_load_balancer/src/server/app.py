import os
import argparse
import time
import random
from flask import Flask, jsonify, request

app = Flask(__name__)

# Use SERVER_ID from env variable
server_id = os.environ.get("SERVER_ID", "1")

# Initialize metrics
metrics_data = {f"server-{server_id}": {"avg_latency_ms": 0, "last_seen": time.time(), "requests": 0}}


@app.route("/route", methods=["POST"])
def route_request():
    latency = random.randint(10, 20)
    metrics_data[f"server-{server_id}"]["requests"] += 1
    metrics_data[f"server-{server_id}"]["avg_latency_ms"] = latency
    metrics_data[f"server-{server_id}"]["last_seen"] = time.time()
    return jsonify({"routed_to": f"server-{server_id}"})


@app.route("/metrics", methods=["GET"])
def metrics():
    return jsonify(metrics_data)


@app.route("/predict", methods=["POST"])
def predict():
    payload = request.get_json() or {}
    features = payload.get("features", [])
    # Return prediction based on features
    return jsonify({"server": f"server-{server_id}", "predicted_load": random.randint(50, 100), "features_received": len(features)})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--debug", action="store_true", help="Run Flask in debug mode")
    args = parser.parse_args()

    app.run(port=args.port, debug=args.debug)
