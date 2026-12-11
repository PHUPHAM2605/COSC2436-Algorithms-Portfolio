
"""
Lab: Cheapest Route -- Weighted Graphs and Dijkstra's Algorithm

Part 1: Implement Dijkstra's algorithm.
Part 2: Compare BFS (fewest hops) vs Dijkstra (lowest cost).
Part 3: Demonstrate why Dijkstra fails with negative weights.
"""

from collections import deque

INFINITY = float("inf")


# ---------------------------------------------------------------------------
# PART 1: Weighted graphs and Dijkstra's algorithm
# ---------------------------------------------------------------------------

def find_lowest_cost_node(costs, processed):
    lowest_cost = INFINITY
    lowest_cost_node = None

    for node, cost in costs.items():
        if node not in processed and cost < lowest_cost:
            lowest_cost = cost
            lowest_cost_node = node

    return lowest_cost_node


def dijkstra(graph, start, finish):
    costs = {}
    parents = {}

    for node in graph:
        costs[node] = INFINITY
        parents[node] = None

    for neighbor, weight in graph[start].items():
        costs[neighbor] = weight
        parents[neighbor] = start

    processed = []
    node = find_lowest_cost_node(costs, processed)

    while node is not None:
        cost = costs[node]
        neighbors = graph[node]

        for neighbor, weight in neighbors.items():
            new_cost = cost + weight

            if new_cost < costs[neighbor]:
                costs[neighbor] = new_cost
                parents[neighbor] = node

        # Processed prevents the same finalized node from being selected
        # repeatedly, allowing the algorithm to make progress and terminate.
        processed.append(node)
        node = find_lowest_cost_node(costs, processed)

    return costs, parents


def build_path(parents, start, finish):
    path = []
    node = finish

    while node is not None:
        path.append(node)
        node = parents.get(node)

    path.reverse()
    return path


# Book's warm-up graph
book_graph = {}
book_graph["start"] = {"a": 6, "b": 2}
book_graph["a"] = {"finish": 1}
book_graph["b"] = {"a": 3, "finish": 5}
book_graph["finish"] = {}


# ---------------------------------------------------------------------------
# PART 2: Fewest hops vs. lowest cost
# ---------------------------------------------------------------------------

def bfs_shortest_path(graph, start, finish):
    queue = deque([start])
    visited = set([start])
    parents = {start: None}

    while queue:
        node = queue.popleft()

        if node == finish:
            break

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                parents[neighbor] = node
                queue.append(neighbor)

    path = []
    node = finish

    while node is not None:
        path.append(node)
        node = parents.get(node)

    path.reverse()
    return path


sf_unweighted = {
    "twin_peaks": ["a", "c"],
    "a": ["b"],
    "b": ["golden_gate"],
    "c": ["d"],
    "d": ["e"],
    "e": ["golden_gate"],
    "golden_gate": [],
}


sf_weighted = {
    "twin_peaks": {"a": 10, "c": 3},
    "a": {"b": 10},
    "b": {"golden_gate": 10},
    "c": {"d": 3},
    "d": {"e": 3},
    "e": {"golden_gate": 3},
    "golden_gate": {},
}


# ---------------------------------------------------------------------------
# PART 3: Negative-weight graph
# ---------------------------------------------------------------------------

# Dijkstra will process b too early because its direct cost is 1.
# The negative edge from a to b later reveals a cheaper route.
# Bellman-Ford correctly handles negative-weight edges.

trade_graph = {}
trade_graph["start"] = {"a": 2, "b": 1}
trade_graph["a"] = {"b": -10}
trade_graph["b"] = {"finish": 5}
trade_graph["finish"] = {}


if __name__ == "__main__":

    # PART 1
    print("=== Part 1: Book's warm-up graph ===")

    costs, parents = dijkstra(book_graph, "start", "finish")

    print("Costs:", costs)
    print("Parents:", parents)

    path = build_path(parents, "start", "finish")
    print("Path:", " -> ".join(path))
    print()

    # PART 2
    print("=== Part 2: Twin Peaks -> Golden Gate Bridge ===")

    hops_path = bfs_shortest_path(
        sf_unweighted, "twin_peaks", "golden_gate"
    )

    print("BFS fewest-hops path:", " -> ".join(hops_path))
    print("BFS hop count:", len(hops_path) - 1)

    sf_costs, sf_parents = dijkstra(
        sf_weighted, "twin_peaks", "golden_gate"
    )

    cheapest_path = build_path(
        sf_parents, "twin_peaks", "golden_gate"
    )

    print("Dijkstra lowest-cost path:", " -> ".join(cheapest_path))
    print("Dijkstra total cost:", sf_costs["golden_gate"])

    # BFS finds the fewest segments.
    # Dijkstra finds the lowest total weight.
    print()

    # PART 3
    print("=== Part 3: Breaking Dijkstra with negative weights ===")

    trade_costs, trade_parents = dijkstra(
        trade_graph, "start", "finish"
    )

    print("Costs:", trade_costs)
    print("Parents:", trade_parents)

    trade_path = build_path(
        trade_parents, "start", "finish"
    )

    print("Path:", " -> ".join(trade_path))
    print("Reported cost to finish:", trade_costs["finish"])
    print("True cheapest cost (by hand): 2 + (-10) + 5 = -3")

    # Node b is processed too early at cost 1, before the negative
    # edge through a is discovered. Dijkstra never reconsiders b,
    # so finish retains an outdated cost.
    # The assumption that processed nodes cannot become cheaper is
    # broken by negative edges. Bellman-Ford handles negative weights.
