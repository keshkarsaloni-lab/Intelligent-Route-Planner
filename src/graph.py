from data.sample_data import locations, roads


class Graph:
    def __init__(self):
        # Adjacency List
        self.graph = {}

    def create_graph(self):
        # Initialize all locations
        for location in locations:
            self.graph[location] = []

        # Add roads (Undirected Graph)
        for source, destination, distance in roads:
            self.graph[source].append((destination, distance))
            self.graph[destination].append((source, distance))

    def display_graph(self):
        print("\n" + "=" * 50)
        print("ADJACENCY LIST REPRESENTATION")
        print("=" * 50)

        for node in self.graph:
            connections = []

            for neighbor, distance in self.graph[node]:
                connections.append(f"{neighbor}({distance} km)")

            print(f"{node} -> {' , '.join(connections)}")

    def validate_graph(self):
        print("\n" + "=" * 50)
        print("GRAPH VALIDATION REPORT")
        print("=" * 50)

        valid = True

        for source, neighbors in self.graph.items():
            for destination, distance in neighbors:
                if distance <= 0:
                    print(f"Invalid Weight Found: {source} -> {destination}")
                    valid = False

        if valid:
            print("All edge weights are valid.")
            print("Graph validation successful.")
        else:
            print("Graph contains errors.")

    def graph_statistics(self):
        total_nodes = len(self.graph)

        total_edges = 0

        for node in self.graph:
            total_edges += len(self.graph[node])

        total_edges = total_edges // 2

        print("\n" + "=" * 50)
        print("GRAPH STATISTICS")
        print("=" * 50)

        print(f"Total Locations (Nodes): {total_nodes}")
        print(f"Total Roads (Edges): {total_edges}")

    def get_graph(self):
        return self.graph