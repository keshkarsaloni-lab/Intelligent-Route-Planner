import heapq


class Dijkstra:
    def __init__(self, graph):
        self.graph = graph

    def shortest_path(self, start, end):

        distances = {}
        previous = {}

        for node in self.graph:
            distances[node] = float('inf')
            previous[node] = None

        distances[start] = 0

        priority_queue = [(0, start)]

        while priority_queue:

            current_distance, current_node = heapq.heappop(priority_queue)

            if current_node == end:
                break

            for neighbor, weight in self.graph[current_node]:

                distance = current_distance + weight

                if distance < distances[neighbor]:

                    distances[neighbor] = distance
                    previous[neighbor] = current_node

                    heapq.heappush(
                        priority_queue,
                        (distance, neighbor)
                    )

        path = []

        current = end

        while current is not None:
            path.append(current)
            current = previous[current]

        path.reverse()

        return path, distances[end]

    def generate_route_summary(self, path, distance):

        print("\n" + "=" * 60)
        print("INTELLIGENT ROUTE PLANNER REPORT")
        print("=" * 60)

        print(f"Source Location      : {path[0]}")
        print(f"Destination Location : {path[-1]}")

        print("\nRoute Sequence:")

        for i, location in enumerate(path, start=1):
            print(f"{i}. {location}")

        print("\nOptimized Route:")
        print(" -> ".join(path))

        print(f"\nTotal Stops          : {len(path)}")
        print(f"Total Distance       : {distance} km")
        print("Algorithm Used       : Dijkstra Algorithm")

        print("=" * 60)