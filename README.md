# Connected Components — Adaptive Algorithm Study

Given **n** 2D points in [0,1]² and a distance threshold **D**, compute the sizes of all connected components sorted in descending order, where two points are connected iff their Euclidean distance ≤ D.

This project implements four algorithms from scratch, benchmarks them across the full (D, n) space, then derives an adaptive dispatcher that always picks the fastest one.

---

## Algorithms

| Algorithm | Approach | Complexity |
|---|---|---|
| **Naive** | O(n²/2) pairwise distance check | O(n²) |
| **KDTree** (custom) | Recursive 2D spatial index built by median splits; BFS with radius queries | O(n log²n) |
| **Partition — matrix** | Grid cells of side D/√2; only 10 neighbor offsets need checking per cell | O(n + 1/D²) |
| **Partition — dict** | Same idea with a sparse hash-map, solving the 1/D² blowup as D → 0 | O(n) |

A fifth variant using **scipy's cKDTree** (C++ backend) was benchmarked for comparison.

---

## Key Insight: Adaptive Dispatcher

No single algorithm wins across all inputs. The matrix partition is fastest for moderate D but allocates a 1/D² grid — it breaks when D → 0. KDTree is great for small D but degrades to O(n² log n) when D → 1 (all points become neighbors). The dict partition is always safe but slower than the matrix variant when D is large.

`connectes.py` selects the algorithm based on empirical thresholds:

```
D ≥ 0.009              → Matrix partition
0.005 < D < 0.009      → KDTree if n ≤ 200k, else Matrix
0.002 < D ≤ 0.005      → Matrix if n ≤ 160k, else KDTree
0.001 < D ≤ 0.002      → Dict if n ≤ 1M · Matrix if n ≤ 1.35M · else KDTree
D ≤ 0.001              → Dict partition
```

---

## Benchmark Results

**All 4 algorithms — D = 0.01** (time in seconds vs. number of points)

![D=0.01 comparison](courbes_resultats/result_0.01.jpeg)

The matrix partition (orange) scales linearly well beyond 1.5M points while the others time out.

**Adaptive dispatcher — D = 0.01**

![D=0.01 final](courbes_finales/connectes_result0.01.jpeg)

The dispatcher reaches 1.6M points in under 25 seconds by always routing to the optimal algorithm. Full benchmark curves across 18 distance thresholds (from D = 0.00001 to D = 0.9) are available in [`courbes_resultats/`](courbes_resultats/) and [`courbes_finales/`](courbes_finales/).

---

## Usage

```bash
# Run on a .pts file (first line: D, then x,y pairs one per line)
python3 connectes.py instance.pts

# Generate test point sets (50 files, n ∈ [3000, 1 600 000])
cd cr_n_ && python3 gene_points.py 50

# Reproduce benchmarks
python3 test.py        # all 4 algorithms → resultat_test/
python3 test_optim.py  # adaptive dispatcher → resultat_finaux/
```

Output is a Python list of component sizes sorted descending, e.g. `[42301, 1823, 17, 3, 1, 1]`.

---

## Stack

Pure Python 3 (stdlib only) for the production solver. `scipy` + `numpy` used solely in comparison benchmarks. No external dependencies required to run `connectes.py`.
