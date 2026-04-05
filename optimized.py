"""Optimized matrix traversal for HPC memory access demonstration."""
import time
import numpy as np


def optimized_sum(matrix: np.ndarray) -> float:
    """Traverse the matrix row by row (cache-friendly for row-major storage)."""
    rows, cols = matrix.shape
    total = 0.0
    for i in range(rows):
        for j in range(cols):
            total += matrix[i, j]
    return total


def main() -> None:
    size = 2000
    np.random.seed(42)
    matrix = np.random.rand(size, size)

    start = time.perf_counter()
    total = optimized_sum(matrix)
    end = time.perf_counter()

    print(f"Matrix size: {size} x {size}")
    print(f"Total sum: {total:.6f}")
    print(f"Optimized Time: {end - start:.6f} seconds")


if __name__ == "__main__":
    main()
