import json
import matplotlib.pyplot as plt

# Load puzzle from file
with open("sudoku_puzzle.json") as f:
    data = json.load(f)

puzzle = data["puzzle"]

# ── CSP Utilities ─────────────────────────────────────────────────────────────

def peers(r, c):
    """All cells that share a row, column, or 3x3 box with (r, c)."""
    p = set()
    for i in range(9):
        p.add((r, i))   # same row
        p.add((i, c))   # same column
    br, bc = 3 * (r // 3), 3 * (c // 3)
    for i in range(br, br + 3):
        for j in range(bc, bc + 3):
            p.add((i, j))   # same box
    p.discard((r, c))
    return p

def build_domains(board):
    """Initialize domains: fixed cells have singleton sets, empty cells get {1..9} minus used."""
    d = {}
    for r in range(9):
        for c in range(9):
            if board[r][c] != 0:
                d[(r, c)] = {board[r][c]}
            else:
                used = {board[i][j] for i, j in peers(r, c) if board[i][j] != 0}
                d[(r, c)] = set(range(1, 10)) - used
    return d

# ── AC-3 Constraint Propagation ───────────────────────────────────────────────

def revise(domains, xi, xj):
    """Remove values from xi's domain that have no support in xj."""
    revised = False
    for v in set(domains[xi]):
        if domains[xj] == {v}:          # xj is already fixed to v
            domains[xi].discard(v)
            revised = True
    return revised

def ac3(domains):
    """Arc-Consistency 3: propagate constraints across all arcs."""
    queue = [(xi, xj) for xi in domains for xj in peers(*xi)]
    while queue:
        xi, xj = queue.pop(0)
        if revise(domains, xi, xj):
            if not domains[xi]:
                return False            # domain wipe-out → contradiction
            for xk in peers(*xi):
                if xk != xj:
                    queue.append((xk, xi))
    return True

# ── Backtracking Search ───────────────────────────────────────────────────────

def backtrack(domains):
    """Backtracking with forward checking via AC-3."""
    if all(len(d) == 1 for d in domains.values()):
        return domains                  # all cells solved
    # MRV: pick cell with smallest domain > 1
    var = min((k for k in domains if len(domains[k]) > 1),
              key=lambda k: len(domains[k]))
    for value in sorted(domains[var]):
        new_d = {k: set(v) for k, v in domains.items()}
        new_d[var] = {value}
        if ac3(new_d):
            result = backtrack(new_d)
            if result:
                return result
    return None

domains  = build_domains(puzzle)
ac3(domains)
solution = backtrack(domains)
board    = [[next(iter(solution[(r, c)])) for c in range(9)] for r in range(9)]

print("Sudoku — CSP Solution (AC-3 + Backtracking)")
print("=" * 45)
for r in range(9):
    if r % 3 == 0 and r != 0:
        print("  ------+-------+------")
    row = "  "
    for c in range(9):
        if c % 3 == 0 and c != 0:
            row += "| "
        row += str(board[r][c]) + " "
    print(row)

# ── Visualization ─────────────────────────────────────────────────────────────

fig, ax = plt.subplots(figsize=(6, 6))
ax.set_xlim(0, 9); ax.set_ylim(0, 9)
ax.set_aspect("equal"); ax.axis("off")

for r in range(9):
    for c in range(9):
        given = puzzle[r][c] != 0
        bg    = "#dce8f5" if given else "white"
        ax.add_patch(plt.Rectangle((c, 8 - r), 1, 1,
                                    facecolor=bg, edgecolor="#aaa", linewidth=0.5))
        color = "#1a1a2e" if given else "#c0392b"
        fw    = "bold" if given else "normal"
        ax.text(c + 0.5, 8 - r + 0.5, str(board[r][c]),
                ha="center", va="center", fontsize=14, color=color, fontweight=fw)

for i in range(10):
    lw = 2.5 if i % 3 == 0 else 0.5
    ax.plot([i, i], [0, 9], "k-", linewidth=lw)
    ax.plot([0, 9], [i, i], "k-", linewidth=lw)

ax.set_title("Sudoku — CSP Solution (AC-3 + Backtracking)", fontsize=13, pad=10)
plt.tight_layout()
plt.savefig("sudoku_output.png", dpi=150)
plt.show()
print("\nOutput saved to sudoku_output.png")
