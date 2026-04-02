# Task 3 — Sudoku Puzzle (CSP)

## Problem Statement
Solve a 9×9 Sudoku grid such that every row, column, and 3×3 box contains each
digit from 1 to 9 exactly once.

## CSP Formulation

| Component   | Definition |
|-------------|-----------|
| Variables   | Each of the 81 cells (r, c) |
| Domain      | {1, 2, ..., 9} for empty cells; singleton for pre-filled cells |
| Constraints | All cells in the same row, column, or 3×3 box must have different values |

## Algorithm — AC-3 + Backtracking

### Step 1: Domain Initialization
Pre-filled cells get singleton domains. For empty cells, the domain is
{1–9} minus values already used by peers (row + column + box).

### Step 2: AC-3 (Arc Consistency 3)
AC-3 propagates constraints before any guessing:
- Maintains a queue of all arcs (cell pairs that constrain each other).
- For each arc (xi, xj): removes values from xi's domain that are
  inconsistent with every value in xj's domain.
- If xj has only one value v, then v is **removed** from xi's domain.
- Repeats until no further reduction is possible.

This alone solves easy/medium puzzles without any search.

### Step 3: Backtracking with MRV
For hard puzzles where AC-3 alone doesn't finish:
- Pick the unsolved cell with the **smallest remaining domain** (MRV).
- Try each candidate value; re-run AC-3 after each assignment.
- If AC-3 detects a contradiction → backtrack.

## Files
| File | Description |
|------|-------------|
| `sudoku_csp.py` | Main Python program |
| `sudoku_puzzle.json` | Input puzzle + expected solution (0 = empty cell) |
| `sudoku_output.png` | Visual grid output (generated on run) |

## How to Run
```bash
pip install matplotlib
python sudoku_csp.py
```

## Sample Output
```
Sudoku — CSP Solution (AC-3 + Backtracking)
=============================================
  5 3 4 | 6 7 8 | 9 1 2
  6 7 2 | 1 9 5 | 3 4 8
  1 9 8 | 3 4 2 | 5 6 7
  ------+-------+------
  8 5 9 | 7 6 1 | 4 2 3
  ...
```
Blue cells = given digits, Red cells = solved by CSP.

## Key Concepts
- **AC-3** reduces search space dramatically through constraint propagation.
- **MRV** ensures backtracking begins at the hardest-to-fill cells.
- Combined, they solve even hard Sudoku puzzles efficiently.
