# Task 2 — Telangana 33-District Map Coloring (CSP)

## Problem Statement
Color all 33 districts of Telangana using 4 colors such that no two neighboring
districts share the same color.

## CSP Formulation

| Component   | Definition |
|-------------|-----------|
| Variables   | All 33 districts of Telangana |
| Domain      | 4 colors: Red (#e74c3c), Green (#2ecc71), Blue (#3498db), Orange (#f39c12) |
| Constraints | Every pair of geographically adjacent districts must have different colors |

## Algorithm — Backtracking with MRV Heuristic

Plain backtracking can be slow on large graphs. This solution adds the
**Minimum Remaining Values (MRV)** heuristic:

> At each step, assign the variable whose domain has the **fewest legal values**
> remaining. This fails early on the hardest-to-color nodes, pruning the search tree.

### Steps
1. Find all unassigned districts.
2. Select the one with the fewest valid colors still available (**MRV**).
3. Try each color; check no neighbor shares it.
4. Recurse; **backtrack** if no color works.

## Files
| File | Description |
|------|-------------|
| `telangana_csp.py` | Main Python program |
| `telangana_districts.json` | All 33 districts + full adjacency graph |
| `telangana_output.png` | Output visualization (generated on run) |

## How to Run
```bash
pip install matplotlib networkx
python telangana_csp.py
```

## Sample Output (partial)
```
Telangana 33-District Map Coloring — CSP Solution
==================================================
  Adilabad                      : #e74c3c
  KumuramBheem                  : #2ecc71
  Mancherial                    : #3498db
  Nirmal                        : #2ecc71
  ...
```
A graph visualization is saved as `telangana_output.png`.

## Key Concept
MRV is a **variable-ordering heuristic** that improves backtracking efficiency by
tackling the most constrained variables first. For 33 nodes, this avoids exploring
thousands of dead-end branches that plain backtracking would encounter.
