class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        #what constitues a Tree
        #n-1 edges and no cycles and all nodes connected

        #for undirected graph, I can use an adjacency list

        if len(edges) != (n-1):
            return False

        adj_list = defaultdict(list)
        for n1, n2 in edges:
            adj_list[n1].append(n2)
            adj_list[n2].append(n1)
        
        visited = set()

        def dfs(node, prev):
            if node in visited:
                return False
            visited.add(node)
            for nei in adj_list[node]:
                if nei == prev:
                    continue
                if not dfs(nei, node): 
                    return False
            return True
        return dfs(0, -1) and len(visited) == n


        





        