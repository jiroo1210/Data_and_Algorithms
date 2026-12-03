def find_degrees(nodes, edges):
    # TODO return a list of degrees for each node in the graph
    # edge is a tuple of two nodes (node1, node2) that are connected by an edge

    degrees = {node:0 for node in nodes}
    for edge in edges:
        degrees[edge[0]] += 1
        degrees[edge[1]] += 1
    
    return sorted([degrees[node] for node in nodes])

# model solution
"""
def find_degrees(nodes, edges):
    degrees = {node: 0 for node in nodes}

    for edge in edges:
        degrees[edge[0]] += 1
        degrees[edge[1]] += 1

    return sorted(degrees.values())
"""

# better solution
""" 
def find_degrees(nodes, edges):
    # TODO return a list of degrees for each node in the graph
    # edge is a tuple of two nodes (node1, node2) that are connected by an edge

    degrees = {node:0 for node in nodes}
    for u,v in edges: # unpack the edge tuple into u and v
        degrees[u] += 1
        degrees[v] += 1

    return sorted(degrees.values())
"""

if __name__ == "__main__":
    nodes = [1, 2, 3, 4, 5]
    edges = [(1, 2), (1, 3), (1, 4), (2, 4), (2, 5), (3, 4), (4, 5)]
    print(find_degrees(nodes, edges)) # [2, 2, 3, 3, 4]

    nodes = [1, 2, 3, 4, 5]
    edges = []
    print(find_degrees(nodes, edges)) # [0, 0, 0, 0, 0]

    nodes = [1, 2, 3, 4, 5]
    edges = [(1, 2), (1, 3), (1, 4), (1, 5)]
    print(find_degrees(nodes, edges)) # [1, 1, 1, 1, 4]