import json
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx

# Load district adjacency data
with open("telangana_districts.json") as f:
    data = json.load(f)

districts = data["districts"]
neighbors = data["neighbors"]
colors    = data["colors"]
domains   = {d: colors[:] for d in districts}

# ── CSP: Backtracking with MRV heuristic ─────────────────────────────────────

def consistent(var, value, assignment):
    return all(assignment.get(nb) != value for nb in neighbors.get(var, []))

def mrv_variable(assignment):
    """Minimum Remaining Values — pick most constrained unassigned variable."""
    unassigned = [v for v in districts if v not in assignment]
    return min(unassigned,
               key=lambda v: len([c for c in domains[v]
                                  if consistent(v, c, assignment)]))

def backtrack(assignment):
    if len(assignment) == len(districts):
        return assignment
    var = mrv_variable(assignment)
    for value in domains[var]:
        if consistent(var, value, assignment):
            assignment[var] = value
            result = backtrack(assignment)
            if result:
                return result
            del assignment[var]
    return None

solution = backtrack({})

if solution:
    print("Telangana 33-District Map Coloring — CSP Solution")
    print("=" * 50)
    for dist, color in solution.items():
        print(f"  {dist:<30s}: {color}")
else:
    print("No solution found.")

# ── Visualization ─────────────────────────────────────────────────────────────

G = nx.Graph()
G.add_nodes_from(districts)
for v, nbs in neighbors.items():
    for nb in nbs:
        G.add_edge(v, nb)

color_labels = {c: f"Color {i+1}" for i, c in enumerate(colors)}
node_colors  = [solution[n] for n in G.nodes()]
pos          = nx.spring_layout(G, seed=7, k=2.8)

fig, ax = plt.subplots(figsize=(18, 13))
nx.draw(G, pos, ax=ax, with_labels=True,
        node_color=node_colors, node_size=1600,
        font_size=6, font_weight="bold",
        edge_color="#444", width=1.4)
patches = [mpatches.Patch(color=c, label=color_labels[c]) for c in colors]
ax.legend(handles=patches, loc="upper left", fontsize=11)
ax.set_title("Telangana — 33 Districts Map Coloring via CSP (MRV Heuristic)",
             fontsize=14, pad=12)
plt.tight_layout()
plt.savefig("telangana_output.png", dpi=150)
plt.show()
print("\nOutput saved to telangana_output.png")
