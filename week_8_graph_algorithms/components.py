def find_components(nodes: list[int], edges: list[tuple[int, int]]) -> list[list[int]]:
    # TODO return a list of connected components in the graph
    if not nodes:
        return []
    graph = {node:[] for node in nodes}
    for u, v in edges:  
        graph[u].append(v)
        graph[v].append(u)
    
    visited = set()
    components = []
    for node in nodes:
        if node not in visited:
            component = []
            dfs(node, graph, visited, component)
            components.append(sorted(component))
    return components

# from last assignment
"""
def connected(nodes, edges):
    graph = {node: [] for node in nodes}
    for u,v in edges:
        graph[u].append(v)
        graph[v].append(u)

    visited = set()
    dfs(nodes[0], graph, visited) # takes 3 arg
    return len(nodes) == len(visited)
"""

# below is variant of dfs from last assignment
def dfs(node, graph, visited, component): # now takes 4 args
    if node in visited:
        return
    visited.add(node)
    component.append(node)

    for next_node in graph[node]:
        dfs(next_node, graph, visited, component)

if __name__ == "__main__":
    nodes = [1, 2, 3, 4, 5, 6, 7, 8]
    edges = [(1, 2), (1, 3), (2, 3), (4, 5), (4, 6), (5, 7), (6, 7)]
    print(find_components(nodes, edges)) # [[1, 2, 3], [4, 5, 6, 7], [8]]

    nodes = [1, 2, 3, 4, 5]
    edges = []
    print(find_components(nodes, edges)) # [[1], [2], [3], [4], [5]]

    nodes = [1, 2, 3, 4, 5]
    edges = [(1, 2), (1, 3), (1, 4), (1, 5)]
    print(find_components(nodes, edges)) # [[1, 2, 3, 4, 5]]