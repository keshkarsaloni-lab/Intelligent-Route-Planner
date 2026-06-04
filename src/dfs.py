class DFS:
    def __init__(self, graph):
        self.graph = graph

    def traverse(self, start):

        visited = set()

        dfs_order = []

        self._dfs(start, visited, dfs_order)

        return dfs_order

    def _dfs(self, node, visited, dfs_order):

        visited.add(node)

        dfs_order.append(node)

        for neighbor, distance in self.graph[node]:

            if neighbor not in visited:
                self._dfs(neighbor, visited, dfs_order)