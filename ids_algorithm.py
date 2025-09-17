graph = {
    '5': ['3', '7'],
    '3': ['2', '4'],
    '7': ['8'],
    '2': [],
    '4': ['8'],
    '8': []
}

# Depth-Limited Search (DLS)
def dls(node, target, depth, graph, visited):
    if depth == 0 and node == target:
        print(node)
        return True
    if depth > 0:
        visited.add(node)
        print(node, end=" ")
        for neighbour in graph[node]:
            if neighbour not in visited:
                if dls(neighbour, target, depth - 1, graph, visited):
                    return True
    return False

# Iterative Deepening Search (IDS)
def ids(start, target, max_depth, graph):
    for depth in range(max_depth + 1):
        visited = set()
        print(f"\nDepth limit = {depth}")
        if dls(start, target, depth, graph, visited):
            print(f"\nTarget {target} found at depth {depth}")
            return
    print(f"\nTarget {target} not found within depth {max_depth}")

# Driver Code
print("Following is Iterative Deepening Search")
ids('5', '8', 3, graph)