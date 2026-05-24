# PAAS: Polar Alternating Annuli Sweep Algorithm

PAAS is a high-performance, hybrid constructive heuristic algorithm for the Traveling Salesperson Problem (TSP).

## Author
**Abdul Rahman Nasser Al-sharif**

## How to use
```python
from paas import hybrid_paas_2opt
nodes = [(10, 10), (50, 50), (20, 20), (80, 80)] 
optimized_path = hybrid_paas_2opt(nodes)