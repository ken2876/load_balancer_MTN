"""
Simulate mobile-money transaction traffic against the load balancer.
Sends transaction payloads representing cash-in, cash-out, transfers, and bill payments.
"""
import requests
import json
import time
import argparse
import random


TXN_TYPES = ["cash_in", "cash_out", "transfer", "bill_payment"]


def _make_txn(i):
    ttype = random.choices(TXN_TYPES, weights=(3, 3, 2, 1), k=1)[0]
    amount = int(abs(random.gauss(5000, 3000))) + 100
    payload = {
        "tx_id": f"txn_{int(time.time()*1000)}_{i}",
        "type": ttype,
        "amount": amount,
        "timestamp": time.time()
    }
    return payload


def simulate_requests(num_requests=10, servers=None, delay=0.05):
    if servers is None:
        servers = ["http://127.0.0.1:8000", "http://127.0.0.1:8001"]

    for i in range(num_requests):
        server = servers[i % len(servers)]
        payload = _make_txn(i)
        try:
            resp = requests.post(f"{server}/route", json=payload, timeout=5)
            print(f"Request {i+1} to {server}: {resp.status_code} {resp.text}")
        except Exception as e:
            print(f"Request {i+1} to {server} failed: {e}")
        time.sleep(delay)

    # print metrics from first server
    if servers:
        try:
            metrics_resp = requests.get(f"{servers[0]}/metrics", timeout=5)
            print("\nMetrics:")
            print(json.dumps(metrics_resp.json(), indent=2))
        except Exception as e:
            print(f"Failed to get metrics: {e}")


def simulate_predictions(num_predictions=3, server=None, model_path=None):
    # if the server exposes /predict we can call it; otherwise skip
    if server is None:
        return
    for i in range(num_predictions):
        payload = {"features": [i]}
        try:
            resp = requests.post(f"{server}/predict", json=payload, timeout=5)
            print(f"Prediction {i+1} to {server}: {resp.json()}")
        except Exception as e:
            print(f"Prediction {i+1} to {server} failed: {e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--requests", type=int, default=50)
    parser.add_argument("--servers", nargs="+", default=["http://127.0.0.1:8000", "http://127.0.0.1:8001"])
    args = parser.parse_args()

    print("=== Simulating transaction requests ===")
    simulate_requests(args.requests, args.servers)
