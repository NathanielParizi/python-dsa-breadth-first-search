from collections import deque


def breadth_first(graph, start):
    """Visit the reachable vertices of an adjacency-list graph in breadth-first order."""
    pending = deque([start])
    seen = set()
    order = []
    while pending:
        node = pending.popleft()
        if node in seen:
            continue
        seen.add(node)
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in seen:
                pending.append(neighbor)
    return order
