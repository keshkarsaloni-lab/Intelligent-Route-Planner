from collections import deque


class BFS:
    def __init__(self, graph):
        self.graph = graph

    def traverse(self, start):
        visited = set()

        queue = deque([start])

        bfs_order = []

        visited.add(start)

        while queue:

            current = queue.popleft()

            bfs_order.append(current)

            for neighbor, distance in self.graph[current]:

                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return bfs_order