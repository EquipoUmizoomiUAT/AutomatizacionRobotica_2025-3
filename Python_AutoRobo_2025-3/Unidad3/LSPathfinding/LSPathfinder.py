import random
import networkx as nx
import matplotlib.pyplot as plt


def draw_graph(graph, start_node, end_node, path=None):
    """
    Visualizes the graph using NetworkX and Matplotlib.

    Args:
        graph (dict): The graph to draw.
        start_node: The designated start node.
        end_node: The designated end node.
        path (list, optional): A specific path to highlight. Defaults to None.
    """
    # 1. Create a NetworkX graph object from your dictionary
    G = nx.Graph()
    for node, neighbors in graph.items():
        for neighbor, weight in neighbors.items():
            G.add_edge(node, neighbor, weight=weight)

    # Set a layout for the nodes. spring_layout is a good general-purpose layout.
    pos = nx.spring_layout(G, seed=42)

    # 2. Draw all the nodes
    nx.draw_networkx_nodes(G, pos, node_size=700, node_color='skyblue')

    # 3. Draw all the edges
    all_edges = nx.draw_networkx_edges(G, pos, width=2, edge_color='gray')

    # 4. Draw labels for nodes and edge weights
    nx.draw_networkx_labels(G, pos, font_size=16, font_family='sans-serif')
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    # If a specific path is provided, highlight it
    if path:
        # Create a list of edges in the path
        path_edges = list(zip(path, path[1:]))

        # Draw the path edges with a different color and thickness
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=4)

        # Highlight the start and end nodes of the path
        nx.draw_networkx_nodes(G, pos, nodelist=[start_node, end_node], node_color='lightgreen')
        nx.draw_networkx_nodes(G, pos, nodelist=[start_node], node_color='blue')
        nx.draw_networkx_nodes(G, pos, nodelist=[end_node], node_color='red')

    # Display the plot
    plt.title("Graph Visualization")
    plt.axis('off')  # Turn off the axis to make it look like a clean graph
    plt.show()


def generate_graph(num_nodes=10, min_connections=2, max_connections=3, min_weight=1, max_weight=100):
    """
    Generates a random, weighted graph.

    Args:
        num_nodes (int): The number of nodes in the graph.
        min_connections (int): Minimum number of connections per node.
        max_connections (int): Maximum number of connections per node.
        min_weight (int): Minimum weight for an edge.
        max_weight (int): Maximum weight for an edge.

    Returns:
        dict: A dictionary representing the graph.
    """
    graph = {node: {} for node in range(num_nodes)}

    nodes = list(range(num_nodes))

    for i in range(num_nodes):
        num_connections = random.randint(min_connections, max_connections)

        # Select potential neighbors, excluding the current node
        available_neighbors = [n for n in nodes if n != i and n not in graph[i]]

        # Connect to a random sample of neighbors
        connections = random.sample(available_neighbors, min(num_connections, len(available_neighbors)))

        for neighbor in connections:
            weight = random.randint(min_weight, max_weight)
            graph[i][neighbor] = weight
            # Ensure the graph is undirected by adding the reverse connection
            if neighbor not in graph or i not in graph[neighbor]:
                graph[neighbor][i] = weight

    return graph


def find_initial_path(graph, start_node, end_node):
    """
    Finds a random path from start_node to end_node using a simple depth-first search.

    Args:
        graph (dict): The graph.
        start_node: The starting node.
        end_node: The target node.

    Returns:
        list: The path as a list of nodes, or None if no path exists.
    """
    path = [start_node]
    visited = {start_node}

    # We use a stack for our iterative DFS
    stack = [(start_node, path)]

    while stack:
        current_node, current_path = stack.pop()

        if current_node == end_node:
            return current_path

        neighbors = list(graph.get(current_node, {}).keys())
        random.shuffle(neighbors)  # Randomize to find a random path

        for neighbor in neighbors:
            if neighbor not in visited:
                new_path = list(current_path)
                new_path.append(neighbor)
                visited.add(neighbor)
                stack.append((neighbor, new_path))

    return None


def calculate_path_score(graph, path):
    """Calculates the total weight of a given path."""
    score = 0
    for i in range(len(path) - 1):
        try:
            score += graph[path[i]][path[i + 1]]
        except KeyError:
            # Handle cases where the path is invalid (no direct edge)
            return float('inf')
    return score


def local_search_optimization(graph, initial_path, start_node, end_node):
    """
    Optimizes a path using a local search approach.

    This function attempts to find a better path by exploring the "neighborhood"
    of the current best path. The neighborhood is defined by swapping two
    non-adjacent nodes in the path and checking if the new path is shorter.
    """
    if not initial_path:
        return None

    best_path = list(initial_path)
    best_score = calculate_path_score(graph, best_path)

    print(f"Initial Path: {best_path} -- Score: {best_score}")

    improved = True
    while improved:
        improved = False

        # Iterate through the path to find opportunities for improvement
        for i in range(1, len(best_path) - 2):
            for j in range(i + 2, len(best_path) - 1):
                # Try swapping two non-adjacent nodes in the path
                temp_path = list(best_path)
                temp_path[i], temp_path[j] = temp_path[j], temp_path[i]

                # Check if the new path is valid (all edges exist) and shorter
                new_score = calculate_path_score(graph, temp_path)

                if new_score < best_score:
                    # Check if the new path is still valid (connected)
                    is_valid = all(node in graph[temp_path[k]] for k, node in enumerate(temp_path[1:], start=0))

                    if is_valid:
                        best_path = temp_path
                        best_score = new_score
                        improved = True
                        print(f"Improvement found! New best path: {best_path} -- Score: {best_score}")
                        # Restart the search from the beginning of the improved path
                        break
            if improved:
                break

    return best_path, best_score


# --- Main Execution ---

if __name__ == "__main__":
    NUM_NODES = 10
    graph = generate_graph(num_nodes=NUM_NODES)

    start_node = 0
    end_node = NUM_NODES - 1

    print("Generated Graph:")
    # ... your print loop ...

    initial_path = find_initial_path(graph, start_node, end_node)

    # Check if a path was found before trying to draw it
    if initial_path:
        print("\nDrawing the initial path...")
        draw_graph(graph, start_node, end_node, path=initial_path)

        final_path, final_score = local_search_optimization(graph, initial_path, start_node, end_node)

        print("\n" + "=" * 30 + "\n")
        print("Optimization complete.")
        print(f"Final Path: {final_path} -- Score: {final_score}")

        print("\nDrawing the final, optimized path...")
        draw_graph(graph, start_node, end_node, path=final_path)
    else:
        print("\nNo initial path could be found between the start and end nodes.")