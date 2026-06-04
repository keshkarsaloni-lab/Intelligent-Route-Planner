import networkx as nx
import matplotlib.pyplot as plt


class GraphVisualizer:

    def __init__(self, roads):
        self.roads = roads

    def draw_graph(self):

        G = nx.Graph()

        # Add roads and distances
        for source, destination, distance in self.roads:
            G.add_edge(
                source,
                destination,
                weight=distance
            )

        plt.figure(figsize=(8, 6))

        pos = nx.spring_layout(
            G,
            seed=42
        )

        nx.draw(
            G,
            pos,
            with_labels=True,
            node_size=2500
        )

        edge_labels = nx.get_edge_attributes(
            G,
            "weight"
        )

        nx.draw_networkx_edge_labels(
            G,
            pos,
            edge_labels=edge_labels
        )

        plt.title(
            "Intelligent Route Planner Graph"
        )

        plt.savefig(
            "outputs/route_graph.png"
        )

        plt.show()