class Dashboard:

    @staticmethod
    def display_report(
            bfs_result,
            dfs_result,
            path,
            distance):

        print("\n")
        print("=" * 70)
        print("INTELLIGENT ROUTE PLANNER ANALYTICS DASHBOARD")
        print("=" * 70)

        print("\nBFS Traversal:")
        print(" -> ".join(bfs_result))

        print("\nDFS Traversal:")
        print(" -> ".join(dfs_result))

        print("\nShortest Route:")
        print(" -> ".join(path))

        print(f"\nTotal Stops    : {len(path)}")
        print(f"Total Distance : {distance} km")

        print("\nAlgorithm Used : Dijkstra Algorithm")

        print("=" * 70)