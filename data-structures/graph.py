# node or vertiex 
# line in name edge

# directed or un directed
# weighted
# cyclic

"""
how can represent graph
1- Adjacency matrix lookup O(1) , size O(n^2)
2- Adjacency list most in interview  size O(n), lookup O(n)
3- Edge list edge = [(,),(,)]
"""

# 2- Adjacency list
# undirected
graph1 = {
    "A": ["D","C","E"],
    "D": ["A"],
    "E": ["A","C"],
    "C": ["A","F","E","G","B"],
    "G": ["C"],
    "F": ["C","B"],
    "B": ["C","F"]
}

# Breadth first search 
#BFS

from collections import deque

def bfs(graph, node):
    visited = set()
    queue = deque([node])
    
    while queue:
        current_node  = queue.popleft()
        if current_node not in visited:
            print(current_node)
            visited.add(current_node)
            for neigbour in graph[current_node]:
                if neigbour not in visited:
                    queue.append(neigbour) 
                    
                    
                         
bfs(graph=graph1, node="A")


#Depth first search
#DFS

# def dfs(graph, node, visited=None):
#     if visited is None:
#         visited = set()
        
#     print(node)
#     visited.add(node)
    
#     for neigbour in graph[node]:
#         if neigbour not in visited:
#             dfs(graph, neigbour, visited)



# dfs(graph=graph1, node="A")