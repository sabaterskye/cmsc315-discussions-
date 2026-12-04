

from collections import deque
import networkx as nx
import matplotlib.pyplot as plt


def bfs(graph, start):
    # BFS uses a queue to visit nearby airports first.
    if start not in graph:
        return []

    visited = set()
    queue = deque([start])
    visited.add(start)
    order = []

    while queue:
        current = queue.popleft()
        order.append(current)

        # Add connected airports that have not been visited yet.
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # BFS visits level by level, unlike DFS, which goes deeper first.
    return order


def display_graph(graph):
    # Create a visual graph using airport codes and connections.
    G = nx.Graph()

    for airport, connections in graph.items():
        for connection in connections:
            G.add_edge(airport, connection)

    pos = nx.spring_layout(G, seed=42)

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color="lightblue",
        node_size=2500,
        font_size=10,
        font_weight="bold"
    )

    plt.title("Airport Connection Graph")
    plt.show()


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # Nodes represent airports.
    # Edges represent direct flight connections.
    graph = {
        "SBY": ["BWI", "PHL"],
        "BWI": ["SBY", "DCA"],
        "PHL": ["SBY", "JFK"],
        "DCA": ["BWI", "ATL"],
        "JFK": ["PHL", "BOS"],
        "ATL": ["DCA"],
        "BOS": ["JFK"]
    }

    # Display the original graph.
    print("\n=== GRAPH STRUCTURE ===")
    for airport, connections in graph.items():
        print(f"{airport}: {connections}")

    display_graph(graph)

    # Start BFS at Salisbury Regional Airport.
    print("\n=== BFS TRAVERSAL ===")
    print("Starting at SBY:", bfs(graph, "SBY"))

    # Add Richmond International Airport and its connections.
    graph["SBY"].append("RIC")
    graph["RIC"] = ["SBY", "ATL"]
    graph["ATL"].append("RIC")

    print("\n=== UPDATED GRAPH ===")
    for airport, connections in graph.items():
        print(f"{airport}: {connections}")

    print("Updated BFS:", bfs(graph, "SBY"))

    # Display the updated graph.
    display_graph(graph)

    # Demonstrate different edge cases.
    print("\n=== EDGE CASE TESTS ===")

    # Edge case 1: Start from a different airport.
    print("Starting at BOS:", bfs(graph, "BOS"))

    # Edge case 2: Include a disconnected airport.
    disconnected_graph = {
        "SBY": ["BWI"],
        "BWI": ["SBY"],
        "DEN": []
    }
    print("Disconnected graph:", bfs(disconnected_graph, "SBY"))

    # Edge case 3: Start with an airport that does not exist.
    print("Missing airport:", bfs(graph, "MIA"))

    # Edge case 4: A graph with only one airport.
    single_node = {"SBY": []}
    print("Single airport:", bfs(single_node, "SBY"))


if __name__ == "__main__":
    main()
