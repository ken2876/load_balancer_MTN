
"""
Router implementations for the load balancer.
Provides round-robin, least-connections, and AI-assisted selection.
"""
from collections import defaultdict
import threading


class Router:
	def __init__(self, servers):
		self.servers = list(servers)
		self._lock = threading.Lock()
		self._rr_index = 0
		# track active transactions (concurrent) per server
		self._active = defaultdict(int)

	def select_server(self, request=None, strategy="round_robin", predicted_load=None):
		"""
		Select a server according to the chosen strategy.
		`request` is a dict-like object that can influence selection.
		Supported strategies: 'round_robin', 'least_connections', 'ai'
		If strategy == 'ai', router will use `predicted_load` to distribute risk.
		"""
		if not self.servers:
			raise RuntimeError("No servers available")

		if strategy == "least_connections":
			server = min(self.servers, key=lambda s: self._active[s])
			return server

		if strategy == "ai":
			# predicted_load: overall expected transactions next minute
			try:
				pred = float(predicted_load) if predicted_load is not None else 0.0
			except Exception:
				pred = 0.0

			# estimate per-server added load if evenly distributed
			share = pred / max(1, len(self.servers))

			# choose server minimizing (active + share)
			server = min(self.servers, key=lambda s: (self._active[s] + share))
			return server

		# default: round-robin
		with self._lock:
			server = self.servers[self._rr_index % len(self.servers)]
			self._rr_index += 1
		return server

	def inc_connection(self, server):
		self._active[server] += 1

	def dec_connection(self, server):
		if self._active[server] > 0:
			self._active[server] -= 1

