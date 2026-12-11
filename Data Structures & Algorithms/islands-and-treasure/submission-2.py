class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        q = deque() 

        ROW, COL = len(grid), len(grid[0])

        INF = pow(2,31) - 1

        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == 0:
                    q.append((r,c))

        time = 1
        while q:
            for _ in range(len(q)):
                r,c = q.popleft()
            
                for ri, ci in [(0,1), (0,-1), (-1,0), (1,0)]:
                    curr_r, curr_c, = ri+r, ci+c
                    if curr_r<0 or curr_c<0 or curr_r>=ROW or curr_c>=COL or grid[curr_r][curr_c]!=INF:
                        continue
                    grid[curr_r][curr_c] = time
                    q.append((curr_r, curr_c))
            time+=1
            
            
