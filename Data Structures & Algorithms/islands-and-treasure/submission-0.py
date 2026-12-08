class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m, n = len(grid), len(grid[0])

        lst = []
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    lst.append((i,j))
        
        def dfs(i,j,cur):
            if not (0<=i<m and 0<=j<n) :
                return
            
            if grid[i][j] == 0 or grid[i][j]==-1:
                return
            if cur+1 >= grid[i][j]:
                return
            else:
                grid[i][j] = cur+1
            for x,y in dirs:
                dfs(i+x,j+y, grid[i][j])

        
        for i,j in lst:
            for x,y in dirs:
                dfs(i+x,j+y, 0) 
        