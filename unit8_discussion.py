"""
============================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
============================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

============================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # Handle a missing starting node or an empty graph.
    if start not in graph:
        return []

    # Track visited nodes to prevent repeated visits.
    visited = {start}

    # A queue uses FIFO to visit nodes level by level.
    queue = deque([start])

    # Store the order in which nodes are visited.
    traversal = []

    while queue:

        # Remove the first node from the queue.
        current = queue.popleft()
        traversal.append(current)

        # Add unvisited neighbors to the queue so they
        # can be explored at the next level.
        for neighbor in graph.get(current, []):

            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # BFS explores level by level, while DFS explores
    # one branch deeply before backtracking.
    return traversal


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ==========================================
    # TODO (Student): CREATE A GRAPH
    # ==========================================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    # Nodes represent movie genres on a streaming platform.
    # Edges represent hypothetical shared viewing preferences.
    # Connections work in both directions.

    graph = {
        "Action": ["Adventure", "Thriller"],
        "Adventure": ["Action", "Sci-Fi", "Comedy"],
        "Thriller": ["Action", "Drama"],
        "Sci-Fi": ["Adventure", "Drama"],
        "Comedy": ["Adventure"],
        "Drama": ["Thriller", "Sci-Fi"]
    }

    print("\n=== GRAPH STRUCTURE ===")

    for node, neighbors in graph.items():
        print(f"{node}: {neighbors}")

    # ==========================================
    # TODO (Student): BFS TRAVERSAL
    # ==========================================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")

    start = "Action"
    result = bfs(graph, start)

    print("Starting node:", start)
    print("Traversal order:", " -> ".join(result))

    # BFS visits immediate neighbors before exploring
    # nodes that are farther from the starting node.
    print("\nLevel-by-level explanation:")
    print("Level 0: Action")
    print("Level 1: Adventure, Thriller")
    print("Level 2: Sci-Fi, Comedy, Drama")

    print("\nStep-by-step traversal:")

    for step, node in enumerate(result, start=1):
        print(f"Step {step}: Visited {node}")

    # Add a new genre and connect it to Thriller.
    # Both adjacency lists are updated to keep
    # the graph undirected.
    graph["Mystery"] = ["Thriller"]
    graph["Thriller"].append("Mystery")

    print("\n=== UPDATED GRAPH ===")
    print("Added node: Mystery")
    print("Added edge: Thriller <-> Mystery")

    for node, neighbors in graph.items():
        print(f"{node}: {neighbors}")

    updated_result = bfs(graph, start)

    print("Updated traversal:",
          " -> ".join(updated_result))

    print("Mystery is now reachable through Thriller.")

    # ==========================================
    # TODO (Student): EDGE CASES
    # ==========================================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge case 1: Start from a different node.
    print("\n1. Different starting node:")
    print("Starting node: Drama")
    print("Traversal:", " -> ".join(bfs(graph, "Drama")))
    print("Changing the starting node changes the traversal order.")

    # Edge case 2: Disconnected graph.
    disconnected_graph = {
        node: neighbors.copy()
        for node, neighbors in graph.items()
    }

    disconnected_graph["Documentary"] = []

    print("\n2. Disconnected graph:")
    print("Traversal:", bfs(disconnected_graph, "Action"))
    print("Documentary is not visited because it is disconnected.")

    # Edge case 3: Missing starting node.
    print("\n3. Missing starting node:")
    print("Result:", bfs(graph, "Unknown"))
    print("An empty list is returned instead of an error.")

    # Edge case 4: Graph with only one node.
    single_graph = {"Action": []}

    print("\n4. Single-node graph:")
    print("Result:", bfs(single_graph, "Action"))
    print("Only the starting node is visited.")

    # Edge case 5: Empty graph.
    print("\n5. Empty graph:")
    print("Result:", bfs({}, "Action"))
    print("No nodes are available, so an empty list is returned.")


if __name__ == "__main__":
    main()