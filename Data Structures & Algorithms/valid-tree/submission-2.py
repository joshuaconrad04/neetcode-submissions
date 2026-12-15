class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if n != len(edges)+1:
            return False
        #valid Tree definition:
            #no cycles and fully connected
        adj_list = defaultdict(list)

        for node1, node2 in edges:
            adj_list[node1].append(node2)
            adj_list[node2].append(node1)
        print(adj_list)

        visited = set()
        def dfs(prev, node):
            if node in visited:
                return False
            visited.add(node)
            
            for nei in adj_list[node]:
                if nei == prev:
                    continue
                if not dfs(node, nei):
                    return False
            return True

        return dfs(-1, 0) and len(visited)==n


        
        