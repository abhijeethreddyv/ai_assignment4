# Task 1 — Australia Map Coloring (CSP)

## Problem Statement
Color the 7 principal states and territories of Australia — WA, NT, SA, Q, NSW, V, T —
using the minimum number of colors such that no two adjacent regions share the same color.

## CSP Formulation

| Component   | Definition |
|-------------|-----------|
| Variables   | Each state/territory: WA, NT, SA, Q, NSW, V, T |
| Domain      | {Red, Green, Blue} for every variable |
| Constraints | Adjacent states must have different colors |

## Algorithm — Backtracking Search
1. Pick the next unassigned variable in order.
2. Try each color in its domain.
3. Check consistency: no neighbor already has this color.
4. If consistent, assign and recurse.
5. If no color works, **backtrack** to the previous variable.

## Files
| File | Description |
|------|-------------|
| `australia_csp.py` | Main Python program |
| `australia_map_data.json` | Graph data: variables, domains, neighbor adjacency |
| `australia_output.png` | Output visualization (generated on run) |

## How to Run
```bash
pip install matplotlib networkx
python australia_csp.py
```

## Sample Output
```
Australia Map Coloring — CSP Solution
======================================
  WA          : Red
  NT          : Green
  SA          : Blue
  Q           : Red
  NSW         : Green
  V           : Red
  T           : Red
```
A graph visualization is saved as `australia_output.png`.

## Key Concept
The **four-color theorem** guarantees any planar map is colorable with 4 colors.
Australia's map is solvable with just **3 colors** using backtracking CSP.
Tasmania (T) has no land neighbors, so it can take any color.
