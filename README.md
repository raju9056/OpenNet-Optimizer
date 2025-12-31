# OpenNet-Optimizer

OpenNet Optimizer: a minimal scaffold demonstrating a distributed simulation framework
for modeling and optimizing resource allocation in streaming and compute clusters.

This repository provides:

- A small Python package `opennet_optimizer` with a simulation harness and load-balancer implementations.
- Example runner at `examples/run_simulation.py` demonstrating round-robin and least-loaded strategies.
- A minimal test suite using `pytest`.

Quickstart

1. Create a virtual environment and install requirements:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run the example (Python-only mode):

```bash
python examples/run_simulation.py
```

3. Run tests:

```bash
pytest -q
```

Notes

- Spark support: `pyspark` is optional. `Simulation.run(..., use_spark=True)` demonstrates how to swap into a Spark assignment flow for stateless balancers.
- The code is intentionally minimal and intended as a starting point for integrating real Spark RDD/DataFrame pipelines and more advanced load-balancing algorithms.

Project files

- [requirements.txt](requirements.txt)
- [.gitignore](.gitignore)
- [src/opennet_optimizer/simulation.py](src/opennet_optimizer/simulation.py)
- [src/opennet_optimizer/load_balancers.py](src/opennet_optimizer/load_balancers.py)
- [examples/run_simulation.py](examples/run_simulation.py)
- [tests/test_simulation.py](tests/test_simulation.py)

If you want, I can:
- Add a Dockerfile for easy Spark demos
- Implement a Spark-native balancer example
- Expand benchmarks and a notebook demonstrating 25% utilization improvement claims
