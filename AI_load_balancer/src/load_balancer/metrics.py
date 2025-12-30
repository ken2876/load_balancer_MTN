"""
Metrics recorder focused on active transactions and transaction counts/amounts.
"""
from collections import defaultdict
import time


class Metrics:
	def __init__(self):
		# counts per server
		self.transaction_count = defaultdict(int)
		# total amount processed per server
		self.total_amount = defaultdict(float)
		# active transactions per server (concurrent)
		self.active_transactions = defaultdict(int)
		# last seen timestamp
		self.last_seen = {}

	def record_start(self, server, amount=None):
		self.transaction_count[server] += 1
		if amount is not None:
			try:
				self.total_amount[server] += float(amount)
			except Exception:
				pass
		self.active_transactions[server] += 1
		self.last_seen[server] = time.time()

	def record_end(self, server):
		if self.active_transactions[server] > 0:
			self.active_transactions[server] -= 1
		self.last_seen[server] = time.time()

	def get_stats(self):
		stats = {}
		servers = set(list(self.transaction_count.keys()) + list(self.total_amount.keys()) + list(self.active_transactions.keys()))
		for server in servers:
			count = self.transaction_count.get(server, 0)
			total_amt = self.total_amount.get(server, 0.0)
			active = self.active_transactions.get(server, 0)
			avg_amt = (total_amt / count) if count else None
			stats[server] = {
				"transactions": count,
				"active_transactions": active,
				"total_amount": total_amt,
				"avg_amount": avg_amt,
				"last_seen": self.last_seen.get(server),
			}
		return stats

