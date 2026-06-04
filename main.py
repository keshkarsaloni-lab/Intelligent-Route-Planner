from src.graph import Graph
from src.bfs import BFS
from src.dfs import DFS
from src.dijkstra import Dijkstra
from src.dashboard import Dashboard
from src.visualization import GraphVisualizer
from data.sample_data import roads

# Create Graph
city_graph = Graph()

city_graph.create_graph()

city_graph.display_graph()

city_graph.validate_graph()

city_graph.graph_statistics()

graph_data = city_graph.get_graph()

# BFS
bfs = BFS(graph_data)

bfs_result = bfs.traverse("A")

print("\n" + "=" * 50)
print("BFS TRAVERSAL")
print("=" * 50)

print(" -> ".join(bfs_result))

# DFS
dfs = DFS(graph_data)

dfs_result = dfs.traverse("A")

print("\n" + "=" * 50)
print("DFS TRAVERSAL")
print("=" * 50)

print(" -> ".join(dfs_result))

print("\n" + "=" * 50)
print("INTELLIGENT ROUTE PLANNER")
print("=" * 50)

source = input("Enter Source Location: ").upper()
destination = input("Enter Destination Location: ").upper()

if source not in graph_data:
    print("Invalid Source Location")
    exit()

if destination not in graph_data:
    print("Invalid Destination Location")
    exit()

dijkstra = Dijkstra(graph_data)

path, distance = dijkstra.shortest_path(
    source,
    destination
)

dijkstra.generate_route_summary(
    path,
    distance
)


Dashboard.display_report(
    bfs_result,
    dfs_result,
    path,
    distance
)

visualizer = GraphVisualizer(roads)

visualizer.draw_graph()