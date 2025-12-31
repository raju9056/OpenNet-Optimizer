from opennet_optimizer.load_balancers import round_robin, least_loaded
from opennet_optimizer.simulation import Node, Cluster, Simulation


def test_round_robin_balances_evenly():
    nodes = [Node(i, capacity=100.0) for i in range(4)]
    cluster = Cluster(nodes)
    chooser = round_robin()
    sim = Simulation(cluster, chooser)
    tasks = [1.0] * 8
    metrics = sim.run(tasks)
    # each node should get 2 tasks -> utilization equal across nodes
    utils = metrics["utilizations"]
    assert all(abs(u - utils[0]) < 1e-6 for u in utils)


def test_least_loaded_prefers_light_nodes():
    nodes = [Node(i, capacity=10.0) for i in range(2)]
    nodes[0].load = 8.0  # preloaded node
    cluster = Cluster(nodes)
    sim = Simulation(cluster, least_loaded)
    tasks = [1.0] * 2
    metrics = sim.run(tasks)
    # the least-loaded node (index 1) should receive at least one task
    assert metrics["utilizations"][1] > 0
