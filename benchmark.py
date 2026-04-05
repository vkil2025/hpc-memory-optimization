"""Benchmark script comparing non-optimized and optimized memory access patterns."""
import time
import statistics
import numpy as np

from non_optimized import non_optimized_sum
from optimized import optimized_sum


def benchmark(func, matrix: np.ndarray, runs: int = 5):
    times = []
    result = None
    for _ in range(runs):
        start = time.perf_counter()
        result = func(matrix)
        end = time.perf_counter()
        times.append(end - start)
    return result, times


def main() -> None:
    size = 2000
    runs = 5
    np.random.seed(42)
    matrix = np.random.rand(size, size)

    non_total, non_times = benchmark(non_optimized_sum, matrix, runs=runs)
    opt_total, opt_times = benchmark(optimized_sum, matrix, runs=runs)

    assert abs(non_total - opt_total) < 1e-6, "Results do not match."

    non_avg = statistics.mean(non_times)
    opt_avg = statistics.mean(opt_times)
    speedup = non_avg / opt_avg if opt_avg else float("inf")

    print("=== HPC Memory Access Optimization Benchmark ===")
    print(f"Matrix size: {size} x {size}")
    print(f"Runs per version: {runs}")
    print()
    print("Non-Optimized Times:")
    for i, t in enumerate(non_times, start=1):
        print(f"  Run {i}: {t:.6f} seconds")
    print(f"Average Non-Optimized Time: {non_avg:.6f} seconds")
    print()
    print("Optimized Times:")
    for i, t in enumerate(opt_times, start=1):
        print(f"  Run {i}: {t:.6f} seconds")
    print(f"Average Optimized Time: {opt_avg:.6f} seconds")
    print()
    print(f"Computed sum: {opt_total:.6f}")
    print(f"Speedup: {speedup:.2f}x")


if __name__ == "__main__":
    main()
