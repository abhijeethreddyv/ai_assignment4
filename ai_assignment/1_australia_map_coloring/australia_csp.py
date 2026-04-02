import json
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx

# Load graph data from sample file
with open("australia_map_data.json") as f:
    data = json.load(f)

variables = data["variables"]
neighbors = data["neighbors"]
colors    = data["colors"]
domains   = {v: colors[:] for v in variables}

# ── CSP: Backtracking ─────────────────────────────────────────────────────────

def consistent(var, value, assignment):
    return all(assignment.get(nb) != value for nb in neighbors[var])

def backtrack(assignment):
    if len(assignment) == len(variables):
        return assignment
    var = next(v for v in variables if v not in assignment)
    for value in domains[var]:
        if consistent(var, value, assignment):
            assignment[var] = value
            result = backtrack(assignment)
            if result:
                return result
            del assignment[var]
    return None

solution = backtrack({})

print("Australia Map Coloring — CSP Solution")
print("=" * 38)
for state, color in solution.items():
    print(f"  {state:12s}: {color}")

# ── Visualization ─────────────────────────────────────────────────────────────

G = nx.Graph()
for v in variables:
    for nb in neighbors[v]:
        G.add_edge(v, nb)

pos = {
    "WA":  (0,  1.0),
    "NT":  (2,  2.0),
    "Q":   (4,  2.0),
    "SA":  (2,  0.0),
    "NSW": (4,  0.0),
    "V":   (4, -1.5),
    "T":   (5, -2.8)
}

hex_map = {"Red": "#e74c3c", "Green": "#2ecc71", "Blue": "#3498db"}
node_colors = [hex_map[solution[n]] for n in G.nodes()]

fig, ax = plt.subplots(figsize=(9, 6))
nx.draw(G, pos, ax=ax, with_labels=True,
        node_color=node_colors, node_size=2500,
        font_size=12, font_weight="bold",
        edge_color="#444", width=2.5)
patches = [mpatches.Patch(color=v, label=k) for k, v in hex_map.items()]
ax.legend(handles=patches, loc="lower left", fontsize=11)
ax.set_title("Australia Map Coloring — CSP Backtracking Solution", fontsize=14, pad=12)
plt.tight_layout()
plt.savefig("australia_output.png", dpi=150)
plt.show()
print("\nOutput saved to australia_output.png")
