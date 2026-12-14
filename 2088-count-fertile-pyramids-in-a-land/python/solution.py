
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m,n = len(grid),len(grid[0])
        @cache
        def dfs(i,j):
            if i<0 or i>=m or j<0 or j>=n:
                return 0
            if grid[i][j]==0:return 0

            return 1 + min(
                dfs(i+1,j-1),
                dfs(i+1,j),
                dfs(i+1,j+1)
            )
        @cache
        def  inv_dfs(i,j):
            if i<0 or i>=m or j<0 or j>=n:
                return 0
            if grid[i][j]==0:return 0

            return 1 + min(
                inv_dfs(i-1,j-1),
                inv_dfs(i-1,j),
                inv_dfs(i-1,j+1)
            )
        res = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j]==0:
                    continue
                res+= dfs(i,j) -1
                res+= inv_dfs(i,j)-1
        return res
            



class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m,n = len(grid),len(grid[0])
        dp = [[0]*n for _ in range(m)]
        res =0
        for i in range(m):
            for j in range(n):
                if grid[i][j]==0:
                    dp[i][j]=-1   
                elif i==0 or j == 0 or j==n-1:
                    dp[i][j]=0
                else:
                    dp[i][j]=1+min(
                        dp[i-1][j-1],
                        dp[i-1][j],
                        dp[i-1][j+1]
                    )
                    res+=dp[i][j]
        for i in range(m-1,-1,-1):
            for j in range(n):
                if grid[i][j]==0:
                    dp[i][j]=-1   
                elif i==m-1 or j == 0 or j==n-1:
                    dp[i][j]=0
                else:
                    dp[i][j]=1+min(
                        dp[i+1][j-1],
                        dp[i+1][j],
                        dp[i+1][j+1]
                    )
                    res+=dp[i][j]
        return res


#Brute force solution that do not work for this .

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m,n = len(grid),len(grid[0])
        res =0
        for i in range(m):
            for j in range(n):
                if grid[i][j]==0:continue
                min_h = min(m-i,j+1,n-j)
                for h in range(2,min_h+1):
                    r = i+h-1
                    valid = True
                    for c in range(j-h+1,j+h):
                        if grid[r][c]==0:
                            valid = False
                            break
                    if not valid:break
                    res+=1
        for i in range(m):
            for j in range(n):
                if grid[i][j]==0:continue
                min_h = min(i+1,j+1,n-j)
                for h in range(2,min_h+1):
                    r = i-h+1
                    valid = True
                    for c in range(j-h+1,j+h):
                        if grid[r][c]==0:
                            valid = False
                            break
                    if not valid:break
                    res+=1
        return res