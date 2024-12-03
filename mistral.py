import networkx as nx
import pyproj

# Define the cylinders
cylinders = [
    {"center": (40.7128, -74.0060), "radius": 0.01},
    {"center": (40.7128, -74.0055), "radius": 0.005},
    {"center": (40.7130, -74.0057), "radius": 0.007},
]

# Convert GPS positions to Cartesian coordinates
proj = pyproj.Proj(proj='latlong', datum='WGS84')
x, y = proj(40.7128, -74.0060)
cylinders_cartesian = [
    {"center": (x, y), "radius": cylinder["radius"]}
    for cylinder in cylinders
]

# Calculate the boundaries of the cylinders
cylinders_bounds = [
    {"min_x": x - cylinder["radius"], "max_x": x + cylinder["radius"], "min_y": y - cylinder["radius"], "max_y": y + cylinder["radius"]}
    for cylinder in cylinders_cartesian
]

# Create the graph
G = nx.Graph()

# Add nodes to the graph
for i in range(100):
    for j in range(100):
        x = i * 0.001
        y = j * 0.001
        if not any(bound["min_x"] <= x <= bound["max_x"] and bound["min_y"] <= y <= bound["max_y"] for bound in cylinders_bounds):
            G.add_node((x, y))

# Add edges to the graph
for i in range(100):
    for j in range(100):
        x1 = i * 0.001
        y1 = j * 0.001
        x2 = (i + 1) * 0.001
        y2 = j * 0.001
        if (x1, y1) in G and (x2, y2) in G:
            G.add_edge((x1, y1), (x2, y2))

# Define the start and end nodes
start = (0, 0)
end = (1, 0)

# Find the optimized route
route = nx.astar_path(G, start, end, heuristic=nx.heuristics.manhattan_distance)

# Convert the Cartesian coordinates back to GPS coordinates
gps_route = [proj(node[0], node[1], inverse=True) for node in route]

# Print the optimized route
print(gps_route)
