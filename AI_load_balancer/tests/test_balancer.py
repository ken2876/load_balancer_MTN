import pytest

from load_balancer.balancer import LoadBalancer


def test_round_robin_routing():
	servers = ["s1", "s2", "s3"]
	lb = LoadBalancer(servers)
	routed = [lb.route_request({}, strategy="round_robin") for _ in range(6)]
	assert routed == ["s1", "s2", "s3", "s1", "s2", "s3"]

