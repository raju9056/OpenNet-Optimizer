from typing import List, Callable, Iterable

class Node:
    def __init__(self, id: int, capacity: float = 1.0):
        self.id = id
        self.capacity = float(capacity)
        self.load = 0.0

    def assign(self, amount: float):
        self.load += float(amount)

    @property
    def utilization(self) -> float:
        return min(self.load / self.capacity, 1.0)


class Cluster:
    def __init__(self, nodes: List[Node]):
        self.nodes = nodes

    def reset(self):
        for n in self.nodes:
            n.load = 0.0


class Simulation:
    """Simple simulation harness for assigning tasks to nodes.

    `load_balancer` should be a callable with signature (task, nodes) -> node_index.
    Stateful balancers (like the provided `round_robin()` factory) are supported
    for local runs. Spark-based parallel runs require stateless balancers.
    """

    def __init__(self, cluster: Cluster, load_balancer: Callable):
        self.cluster = cluster
        self.load_balancer = load_balancer

    def run(self, tasks: Iterable[float], use_spark: bool = False):
        """Run simulation.

        tasks: an iterable of numeric load values (e.g., request sizes)
        use_spark: if True, attempt a Spark parallel assignment (requires pyspark)
        """
        self.cluster.reset()
        task_list = list(tasks)

        if use_spark:
            try:
                from pyspark import SparkContext
            except Exception as e:
                raise RuntimeError("pyspark not available: %s" % e)

            # Spark mode requires a stateless balancer that depends only on task and nodes' static info.
            sc = SparkContext.getOrCreate()
            # Broadcast node ids and current loads (we'll treat loads as zero before assignment)
            node_meta = [(n.id, n.capacity) for n in self.cluster.nodes]
            b_nodes = sc.broadcast(node_meta)

            def assign_task(t):
                # balancer must accept (task, nodes_meta) and return index
                idx = self.load_balancer(t, b_nodes.value)
                return (idx, float(t))

            assignments = sc.parallelize(task_list).map(assign_task).collect()
            for idx, amt in assignments:
                self.cluster.nodes[idx].assign(amt)

            sc.stop()

        else:
            for t in task_list:
                idx = self.load_balancer(t, self.cluster.nodes)
                self.cluster.nodes[idx].assign(t)

        return self.metrics()

    def metrics(self):
        nodes = self.cluster.nodes
        utilizations = [n.utilization for n in nodes]
        avg_util = sum(utilizations) / len(utilizations) if nodes else 0.0
        # simple proxy for latency: higher utilization -> higher latency
        avg_latency = sum(1.0 / (1.0 - min(u, 0.99)) for u in utilizations) / len(utilizations) if nodes else 0.0
        return {
            "utilizations": utilizations,
            "avg_utilization": avg_util,
            "avg_latency_proxy": avg_latency,
        }
