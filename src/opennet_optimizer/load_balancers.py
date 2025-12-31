import random
from typing import Callable, List

def round_robin() -> Callable[[float, List[object]], int]:
    """Return a stateful round-robin chooser.

    Usage:
        chooser = round_robin()
        idx = chooser(task, nodes)
    """
    state = {"idx": 0}

    def choose(task, nodes):
        if not nodes:
            raise ValueError("No nodes available")
        i = state["idx"] % len(nodes)
        state["idx"] += 1
        return i

    return choose


def least_loaded(task, nodes):
    """Stateless chooser: pick node with smallest current load."""
    if not nodes:
        raise ValueError("No nodes available")
    return min(range(len(nodes)), key=lambda i: nodes[i].load)


def random_choice(task, nodes):
    if not nodes:
        raise ValueError("No nodes available")
    return random.randrange(len(nodes))
