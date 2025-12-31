"""Example runner for OpenNet Optimizer simulation."""
from opennet_optimizer.load_balancers import round_robin, least_loaded, random_choice
from opennet_optimizer.simulation import Node, Cluster, Simulation


def simple_demo():
    nodes = [Node(i, capacity=10.0) for i in range(4)]
    cluster = Cluster(nodes)

    # create a stateful round-robin chooser
    rr = round_robin()

    # tasks: 100 small requests of size 1.0
    tasks = [1.0] * 100

    sim = Simulation(cluster, rr)
    metrics = sim.run(tasks)
    print("Round-robin metrics:")
    print(metrics)

    # least-loaded (stateless) reset and run
    sim = Simulation(cluster, least_loaded)
    metrics = sim.run(tasks)
    print("Least-loaded metrics:")
    print(metrics)


if __name__ == "__main__":
    simple_demo()
