# CSV Processing Benchmark: Lists vs. Generators

## Project Overview

This project demonstrates the memory impact of two Python strategies for processing
large CSV datasets with 1,000,000+ rows:

- **In-memory list:** loads the entire dataset into RAM before processing.
- **Generator/streaming:** processes one row at a time with constant memory usage.

## Benchmark Results

Processing a 1,000,000 row CSV file, about 45 MB:

| Method | Peak Memory Usage | Notes |
| --- | ---: | --- |
| List | 567.66 MB | Loads all objects into RAM. Unscalable for larger files. |
| Generator | 0.18 MB | Uses constant memory by streaming rows. |

Improvement factor: about **3,154x less peak RAM**.

## How to Run

Generate the dataset:

```bash
python generate_data.py
```

Run the list-vs-generator comparison:

```bash
python analysis.py
```

Run only the optimized streaming analyzer:

```bash
python optimizer.py
```

## Key Learnings

Lists consume memory proportional to dataset size, or `O(n)`.
Generators consume constant memory, or `O(1)`, regardless of dataset size.

For large-scale CSV processing in Python, prefer streaming rows over bulk loading.
