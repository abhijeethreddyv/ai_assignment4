# Task 4 — Cryptarithmetic Puzzle (CSP)

## Problem Statement
Solve the classic cryptarithmetic puzzle from AIMA Fig. 5.2a:

```
    S E N D
  + M O R E
  ---------
  M O N E Y
```

Each letter represents a unique digit (0–9). Find the assignment that makes
the addition arithmetically correct.

## CSP Formulation

| Component   | Definition |
|-------------|-----------|
| Variables   | S, E, N, D, M, O, R, Y  (8 unique letters) |
| Domain      | {0, 1, 2, ..., 9} for each letter |
| Constraints | All-different: each letter must map to a distinct digit |
|             | Leading-zero: S ≠ 0, M ≠ 0 |
|             | Arithmetic: SEND + MORE = MONEY |

## Algorithm — Permutation Search with Constraint Pruning

1. Generate permutations of 8 digits chosen from {0–9}.
2. Map each permutation to the 8 letters.
3. **Prune early**: skip any assignment where S=0 or M=0.
4. Compute SEND, MORE, MONEY from the assignment.
5. Accept if SEND + MORE = MONEY exactly.

### Why this works as CSP
The all-different constraint eliminates assignments where two letters share a digit.
The leading-zero constraint prunes a large fraction of remaining candidates.
The arithmetic constraint is checked last and uniquely identifies the solution.

## Files
| File | Description |
|------|-------------|
| `cryptarithmetic_csp.py` | Main Python program |
| `cryptarithmetic_puzzle.json` | Puzzle definition: letters, constraints, expected answer |
| `cryptarithmetic_output.png` | Visualization of the solution (generated on run) |

## How to Run
```bash
pip install matplotlib
python cryptarithmetic_csp.py
```

## Solution
```
Letter assignments:
  S = 9,  E = 5,  N = 6,  D = 7
  M = 1,  O = 0,  R = 8,  Y = 2

  9567 + 1085 = 10652  ✓
```

## Key Concepts
- **Cryptarithmetic** is a classic CSP where variables are letters and the
  constraint is an arithmetic equation.
- The **all-different** constraint is implicit: permutations guarantee uniqueness.
- **Constraint propagation** (pruning leading zeros early) drastically reduces
  the search space from 10! ≈ 3.6M to a manageable set.
- This puzzle has exactly **one** solution.
