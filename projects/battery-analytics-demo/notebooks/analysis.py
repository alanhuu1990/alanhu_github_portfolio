
"""Synthetic battery analytics demo.
Generates random cell voltages and simple imbalance checks.
"""
import random

random.seed(42)
N = 12
cells = [3.2 + random.uniform(-0.01, 0.01) for _ in range(N)]
delta = max(cells) - min(cells)
print(f"Cells: {[round(c,3) for c in cells]}
Delta: {delta:.3f} V")
