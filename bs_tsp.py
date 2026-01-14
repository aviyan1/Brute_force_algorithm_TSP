import numpy as np
import matplotlib.pyplot as plt
import networkx as nx
import random
import copy
import time

# 1. Manual Input
try:
    val = input("Enter the number of cities: ")
    num_cities = int(val)
    if num_cities < 3:
        num_cities = 3
except ValueError:
    print("Invalid input, using 10 cities.")
    num_cities = 10

# 2. Setup Cities and Distance Function
cities_pos = np.random.rand(num_cities, 2) * 100
pos = {i: (cities_pos[i, 0], cities_pos[i, 1]) for i in range(num_cities)}

def get_dist(p1, p2):
    # Using integer distances as requested previously
    return int(round(np.linalg.norm(p1 - p2)))

def total_distance(route):
    dist = 0
    for i in range(len(route)):
        dist += get_dist(cities_pos[route[i]], cities_pos[route[(i + 1) % num_cities]])
    return dist

# 3. BSO Parameters
pop_size = 50
max_iter = 100
prob_one_cluster = 0.8 

# Initialize Population
population = [random.sample(range(num_cities), num_cities) for _ in range(pop_size)]

# 4. Brain Storm Optimization Loop
best_route = None
min_dist = float('inf')

print(f"Brainstorming the best route for {num_cities} cities...")
start_time = time.time()

for iteration in range(max_iter):
    # Sort by fitness (simulating clustering)
    population.sort(key=total_distance)
    
    if total_distance(population[0]) < min_dist:
        min_dist = total_distance(population[0])
        best_route = population[0]

    new_population = []
    for _ in range(pop_size):
        if random.random() < prob_one_cluster:
            base_idea = copy.deepcopy(random.choice(population[:10]))
        else:
            idea1 = random.choice(population[:25])
            idea2 = random.choice(population[25:])
            base_idea = copy.deepcopy(idea1)
            cut = random.randint(1, num_cities-2)
            base_idea = base_idea[:cut] + [c for c in idea2 if c not in base_idea[:cut]]

        # Mutation (Refining the thought)
        if num_cities > 1:
            i, j = random.sample(range(num_cities), 2)
            base_idea[i], base_idea[j] = base_idea[j], base_idea[i]
        
        new_population.append(base_idea)
    
    population = new_population

duration = time.time() - start_time
print(f"Optimization finished in {duration:.4f} seconds.")

# 5. Visualization
fig, axes = plt.subplots(1, 2, figsize=(18, 8))

# --- Left Plot: Original Graph (Complete) ---
ax1 = axes[0]
G_complete = nx.complete_graph(num_cities)
nx.draw_networkx_nodes(G_complete, pos, ax=ax1, node_color='skyblue', node_size=600)
nx.draw_networkx_labels(G_complete, pos, ax=ax1)
nx.draw_networkx_edges(G_complete, pos, ax=ax1, alpha=0.2, edge_color='gray')

# Add edge labels to show original distances (Integers)
all_edge_labels = {(u, v): get_dist(cities_pos[u], cities_pos[v]) for u, v in G_complete.edges()}
nx.draw_networkx_edge_labels(G_complete, pos, edge_labels=all_edge_labels, ax=ax1, font_size=7)

ax1.set_title(f"Original Graph\n(All Possible Connections)")
ax1.axis('off')

# --- Right Plot: BSO Result ---
ax2 = axes[1]
path_edges = [(best_route[i], best_route[(i + 1) % num_cities]) for i in range(num_cities)]

nx.draw_networkx_nodes(G_complete, pos, ax=ax2, node_color='skyblue', node_size=600)
nx.draw_networkx_labels(G_complete, pos, ax=ax2)
nx.draw_networkx_edges(G_complete, pos, edgelist=path_edges, ax=ax2, edge_color='blue', width=3)

# Highlight Start Point in Orange
nx.draw_networkx_nodes(G_complete, pos, nodelist=[best_route[0]], ax=ax2, node_color='orange', node_size=900)

# Path distance labels
path_labels = {(u, v): get_dist(cities_pos[u], cities_pos[v]) for u, v in path_edges}
nx.draw_networkx_edge_labels(G_complete, pos, edge_labels=path_labels, ax=ax2, font_size=10, font_color='blue')

ax2.set_title(f"BSO Optimized Path\nTotal Distance: {int(min_dist)}")
ax2.axis('off')

plt.tight_layout()
plt.show()