class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        

        adj_list = defaultdict(list)
        for n1,n2 in edges:
            adj_list[n1].append(n2)
            adj_list[n2].append(n1)
        visit = set()
        res = 0
        
        def dfs(node, prev):
            if node in visit:
                return 
            visit.add(node)
            for nei in adj_list[node]:
                if nei == prev:
                    continue
                dfs(nei, node)

        for n in range(n):
            if n in visit:
                continue
            res+=1
            dfs(n, n-1)
        return res
        