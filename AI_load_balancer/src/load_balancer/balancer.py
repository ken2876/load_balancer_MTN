"""
Load Balancer Core Logic
Handles request distribution between transaction microservices.
Supports AI-assisted routing that uses a prediction model to avoid overload.
"""
from .router import Router
from .metrics import Metrics


class LoadBalancer:
    def __init__(self, servers, predictor=None):
        self.servers = list(servers)
        self.router = Router(self.servers)
        self.metrics = Metrics()
        # predictor: callable(prediction_features) -> predicted_load
        self.predictor = predictor

    def route_request(self, request=None, strategy="ai"):
        """
        Route a transaction request. By default uses 'ai' strategy when a predictor
        is available; falls back to round-robin or least_connections when requested.
        `request` is expected to be a dict containing transaction details.
        Returns the selected server identifier.
        """
        # compute prediction if predictor available and strategy == ai
        predicted_load = None
        if strategy == "ai" and self.predictor is not None:
            try:
                # build simple features: minute_of_day, is_salary_day, evening_peak if present
                features = {}
                ts = request.get("timestamp") if isinstance(request, dict) else None
                features.update({"now": ts})
                predicted_load = self.predictor(features)
            except Exception:
                predicted_load = None

        selected_server = self.router.select_server(request, strategy=strategy, predicted_load=predicted_load)

        # mark start of transaction
        amount = None
        if isinstance(request, dict):
            amount = request.get("amount")
        self.router.inc_connection(selected_server)
        self.metrics.record_start(selected_server, amount=amount)
        return selected_server

    def release_server(self, server):
        """Release a server after transaction completion."""
        self.router.dec_connection(server)
        self.metrics.record_end(server)

    def get_metrics(self):
        """Expose metrics."""
        return self.metrics.get_stats()
