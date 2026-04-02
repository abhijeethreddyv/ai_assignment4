import json
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from itertools import permutations

# Load puzzle definition from file
with open("cryptarithmetic_puzzle.json") as f:
    data = json.load(f)

letters   = data["letters"]           # unique letters
no_lead   = data["no_leading_zero"]   # must not be 0
word1     = data["word1"]
word2     = data["word2"]
result_w  = data["result"]

def word_value(word, assignment):
    v = 0
    for ch in word:
        v = v * 10 + assignment[ch]
    return v

# ── CSP: Backtracking over digit assignments ──────────────────────────────────

def solve(letters, no_lead):
    for perm in permutations(range(10), len(letters)):
        assignment = dict(zip(letters, perm))
        # Leading-zero constraint
        if any(assignment[l] == 0 for l in no_lead):
            continue
        v1 = word_value(word1, assignment)
        v2 = word_value(word2, assignment)
        vr = word_value(result_w, assignment)
        if v1 + v2 == vr:
            return assignment, v1, v2, vr
    return None

solution_data = solve(letters, no_lead)

if solution_data:
    assignment, v1, v2, vr = solution_data
    print(f"Cryptarithmetic CSP — {word1} + {word2} = {result_w}")
    print("=" * 42)
    print("Letter assignments:")
    for l, d in assignment.items():
        print(f"  {l} = {d}")
    print(f"\n  {word1}  =  {v1}")
    print(f"  {word2}  =  {v2}")
    print(f"  {result_w} = {vr}")
    print(f"\n  Verification: {v1} + {v2} = {vr}  →  {'✓ CORRECT' if v1+v2==vr else '✗ WRONG'}")
else:
    print("No solution found.")

# ── Visualization ─────────────────────────────────────────────────────────────

def to_digits(word):
    return " ".join(str(assignment[ch]) for ch in word)

fig, ax = plt.subplots(figsize=(7, 5))
ax.axis("off")
ax.set_xlim(0, 10); ax.set_ylim(0, 10)

# Title
ax.text(5, 9.3, f"{word1}  +  {word2}  =  {result_w}",
        ha="center", fontsize=16, fontweight="bold", color="#1a1a2e")

# Puzzle rows
rows = [
    (f"    {word1}", f"{v1:>10}",  "#2980b9"),
    (f"+   {word2}", f"+{v2:>9}", "#27ae60"),
    ("─" * 16,       "─" * 10,    "#555555"),
    (f"  {result_w}", f"{vr:>10}", "#c0392b"),
]
y_pos = [7.5, 6.0, 4.8, 3.5]
for (label, val, color), y in zip(rows, y_pos):
    ax.text(1.5, y, label, fontsize=15, fontfamily="monospace",
            color=color, va="center", fontweight="bold")
    if "─" not in label:
        ax.text(8.5, y, val, fontsize=15, fontfamily="monospace",
                color=color, va="center", ha="right")

# Digit mapping table
mapping = "  " + "   ".join(f"{l}={assignment[l]}" for l in letters)
ax.text(5, 1.8, "Letter → Digit Mapping", ha="center",
        fontsize=11, color="#555", fontstyle="italic")
ax.text(5, 1.1, mapping, ha="center", fontsize=11,
        fontfamily="monospace", color="#333")

plt.tight_layout()
plt.savefig("cryptarithmetic_output.png", dpi=150)
plt.show()
print("\nOutput saved to cryptarithmetic_output.png")
