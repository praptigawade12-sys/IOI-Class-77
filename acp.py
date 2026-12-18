def dfs(graph, node, visited):
    visited.add(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)


def count_islands(graph):
    visited = set()
    islands = 0

    for node in graph:
        if node not in visited:
            dfs(graph, node, visited)
            islands += 1

    return islands


graph = {
    1: [2, 3],
    2: [1, 3],
    3: [1, 2],
    4: [5],
    5: [4],
    6: [7],
    7: [6],
    8: []
}

print("Number of Islands:", count_islands(graph))