def connected(nodes: list[int], edges: list[tuple[int, int]]) -> bool:
    # TODO return True if the graph is connected, False otherwise
    if not nodes: 
        return True
    if len(nodes) == 1:
        return True
    graph = {node: set() for node in nodes}
    for u, v in edges:
        graph[u].add(v)
        graph[v].add(u)

    visited = set()
    traversal_stack = [nodes[0]]
    while traversal_stack:
        current_node = traversal_stack.pop()
        for neighbor in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                traversal_stack.append(neighbor)
    
    return len(visited) == len(nodes)

# model solution

"""
def connected(nodes, edges):
    graph = {node: [] for node in nodes}
    for edge in edges:
        graph[edge[0]].append(edge[1])
        graph[edge[1]].append(edge[0])

    visited = set()
    dfs(nodes[0], graph, visited)
    return len(nodes) == len(visited)

def dfs(node, graph, visited):
    if node in visited:
        return
    visited.add(node)

    for next_node in graph[node]:
        dfs(next_node, graph, visited)
"""

# better solution
"""
def connected(nodes, edges):
    graph = {node: [] for node in nodes}
    for u,v in edges:
        graph[u].append(v)
        graph[v].append(u)

    visited = set()
    dfs(nodes[0], graph, visited)
    return len(nodes) == len(visited)

def dfs(node, graph, visited):
    if node in visited:
        return
    visited.add(node)

    for next_node in graph[node]:
        dfs(next_node, graph, visited)
"""
# is variation of text
"""
def visit(self, node):
    if node in self.visited:
        return
    self.visited.add(node)

    for next_node in self.graph[node]:
        sself.visit(next_node)
"""

if __name__ == "__main__":
    nodes = [1, 2, 3, 4, 5]
    edges = [(1, 2), (1, 3), (1, 4), (2, 4), (2, 5), (3, 4), (4, 5)]
    print(connected(nodes, edges)) # True

    nodes = [1, 2, 3, 4, 5, 6, 7, 8]
    edges = [(1, 2), (1, 3), (2, 3), (4, 5), (4, 6), (5, 7), (6, 7)]
    print(connected(nodes, edges)) # False

    nodes = [1, 2, 3, 4, 5]
    edges = []
    print(connected(nodes, edges)) # False

    nodes = [1, 2, 3, 4, 5]
    edges = [(1, 2), (1, 3), (1, 4), (1, 5)]
    print(connected(nodes, edges)) # True