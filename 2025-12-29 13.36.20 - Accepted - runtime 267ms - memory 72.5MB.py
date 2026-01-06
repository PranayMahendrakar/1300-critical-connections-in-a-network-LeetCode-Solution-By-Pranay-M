class Solution:
    def criticalConnections(self, n: int, connections: List[List[int]]) -> List[List[int]]:
        from collections import defaultdict
        import sys
        sys.setrecursionlimit(200000)
        
        # Build adjacency list
        graph = defaultdict(list)
        for u, v in connections:
            graph[u].append(v)
            graph[v].append(u)
        
        # Tarjan's algorithm for finding bridges
        disc = [-1] * n  # Discovery time
        low = [-1] * n   # Lowest reachable discovery time
        bridges = []
        time = [0]
        
        def dfs(node, parent):
            disc[node] = low[node] = time[0]
            time[0] += 1
            
            for neighbor in graph[node]:
                if disc[neighbor] == -1:  # Not visited
                    dfs(neighbor, node)
                    low[node] = min(low[node], low[neighbor])
                    
                    # If low[neighbor] > disc[node], edge is a bridge
                    if low[neighbor] > disc[node]:
                        bridges.append([node, neighbor])
                elif neighbor != parent:
                    low[node] = min(low[node], disc[neighbor])
        
        # Start DFS from node 0
        dfs(0, -1)
        
        return bridges