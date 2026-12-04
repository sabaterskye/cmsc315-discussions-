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

Completing this assignment helped me better understand how graphs are structured and how Breadth-First Search (BFS) works when navigating connections between different nodes. I used an aviation example with airport codes to represent airports as nodes and flight connections as edges. I also decided to take it a step further by using Matplotlib and NetworkX to create a visual graph rather than just displaying the adjacency list. I found this helpful because it made the connections easier to understand and follow.

One challenge I encountered was understanding how to properly implement the queue and visited set to make sure nodes were not revisited. I overcame this by testing different starting airports and adding new connections to see how the traversal changed. I also included edge cases to better understand how BFS handles disconnected nodes and missing starting points.

Conceptually, BFS explores nodes level by level, while Depth-First Search (DFS) follows one path as far as possible before backtracking. In real-world applications, BFS could help identify the fewest connections between airports, while DFS could be useful for exploring routes or navigating network structures.
