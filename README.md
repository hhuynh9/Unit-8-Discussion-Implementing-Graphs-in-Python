# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

## Reflection

I learned how graphs represent relationships between different objects and how breadth-first
search explores those relationships. I used a Python dictionary
to represent an adjacency list and a deque to process nodes
in first-in, first-out order.

One challenge was understanding how to prevent the algorithm
from revisiting nodes, especially when connections worked in
both directions. I addressed this by using a visited set and
marking each node as visited before adding it to the queue.
I also included edge cases involving disconnected graphs,
missing starting nodes, and empty graphs.

BFS and DFS both explore graphs, but they approach traversal
differently. BFS visits neighboring nodes level by level,
while DFS explores one branch deeply before backtracking.
BFS is useful for finding shortest paths in unweighted graphs,
while DFS is useful for dependency analysis and cycle detection.

A real-world example is a streaming recommendation system.
BFS can explore closely related genres, while DFS can discover
less obvious recommendations through deeper connections.
Overall, this assignment helped me understand how choosing
the correct traversal algorithm depends on the problem.

