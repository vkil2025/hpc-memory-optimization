# HPC Optimization Demo: Memory Access Optimization

This project demonstrates a simple high-performance computing (HPC) optimization technique:
improving data access patterns to increase cache efficiency.

## Files
- `non_optimized.py` - Column-wise traversal of a row-major NumPy array
- `optimized.py` - Row-wise traversal of the same array
- `benchmark.py` - Compares both implementations across multiple runs

## Why this matters
In HPC, data locality strongly affects performance. Accessing memory in the order it is laid out
improves cache utilization and reduces execution time.

## How to run

```bash
pip install -r requirements.txt
python non_optimized.py
python optimized.py
python benchmark.py
```

## Expected outcome
The optimized version should run faster than the non-optimized version because it uses a
cache-friendly row-major traversal pattern.
