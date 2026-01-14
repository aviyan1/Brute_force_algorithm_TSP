import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from itertools import permutations
import math
import time

# 1. Manual Input
try:
    val = input("Enter the number of cities (keep it under 10 for speed): ")
    num_cities = int(val)
except ValueError:
    print("Invalid input, using 5 cities.")
    num_cities = 5

# 2. Setup Cities
cities = range(num_cities)
# We multiply by 100 to make the integers more varied and readable
pos = {i: (np.random.rand() * 100, np.random.rand() * 100) for i in cities}

def calculate_dist_int(p1, p2):
    # Rounding to the nearest integer
    return int(round(np.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)))

# 3. Brute Force Calculation
def brute_force_tsp(cities, pos):
    start_node = 0
    remaining_cities = [c for c in cities if c != start_node]
    min_path = None
    min_distance = float('inf')
    
    start_time = time.time()
    for p in permutations(remaining_cities):
        current_path = [start_node] + list(p) + [start_node]
        current_distance = 0
        for i in range(len(current_path) - 1):
            current_distance += calculate_dist_int(pos[current_path[i]], pos[current_path[i+1]])
            
        if current_distance < min_distance:
            min_distance = current_distance
            min_path = current_path
            
    end_time = time.time()
    return min_path, min_distance, (end_time - start_time)

best_path, best_dist, duration = brute_force_tsp(cities, pos)

# 4. Visualization
fig, axes = plt.subplots(1, 2, figsize=(18, 9))

# --- Left Plot: Original Graph with ALL Distances ---
ax1 = axes[0]
G_complete = nx.complete_graph(num_cities)
nx.draw_networkx_nodes(G_complete, pos, ax=ax1, node_color='skyblue', node_size=600)
nx.draw_networkx_labels(G_complete, pos, ax=ax1)
nx.draw_networkx_edges(G_complete, pos, ax=ax1, alpha=0.3, edge_color='gray')

# Generate labels for every possible connection
all_edge_labels = { (u, v): calculate_dist_int(pos[u], pos[v]) for u, v in G_complete.edges() }
nx.draw_networkx_edge_labels(G_complete, pos, edge_labels=all_edge_labels, ax=ax1, font_size=8)

ax1.set_title(f"Original Graph (All Distances)\nPossible Routes: {math.factorial(num_cities-1)}")
ax1.axis('off')

# --- Right Plot: Optimal Path with Int Distances ---
ax2 = axes[1]
path_edges = [(best_path[i], best_path[i+1]) for i in range(len(best_path)-1)]
G_path = nx.Graph()
G_path.add_nodes_from(cities)
G_path.add_edges_from(path_edges)

nx.draw_networkx_nodes(G_path, pos, ax=ax2, node_color='skyblue', node_size=600)
nx.draw_networkx_labels(G_path, pos, ax=ax2)
nx.draw_networkx_edges(G_path, pos, edgelist=path_edges, ax=ax2, edge_color='green', width=4)

# Generate labels for just the winning path
path_edge_labels = { (u, v): calculate_dist_int(pos[u], pos[v]) for u, v in path_edges }
nx.draw_networkx_edge_labels(G_path, pos, edge_labels=path_edge_labels, ax=ax2, font_size=12, font_color='red')

# Mark the Start Node in Orange
nx.draw_networkx_nodes(G_path, pos, nodelist=[best_path[0]], ax=ax2, node_color='orange', node_size=900)

ax2.set_title(f"Optimal TSP Path (Integer Distances)\nTotal Distance: {int(best_dist)}")
ax2.axis('off')

plt.tight_layout()
plt.show()