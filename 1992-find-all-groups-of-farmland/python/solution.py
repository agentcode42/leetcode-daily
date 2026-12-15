class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        row,col = len(land),len(land[0])
        visited = set()
        res = []
        for i in range(row):
            for j in range(col):
                if land[i][j]==0:continue
                if (i,j) in visited:continue
                r1,c1,r2,c2 = i,j,i,j
                for r in range(r1,row):
                    if land[r][c1]:r2=r
                    else:break
                for c in range(c1,col):
                    if land[r2][c]:c2=c
                    else:break
                res.append([r1,c1,r2,c2])
                for r in range(r1,r2+1):
                    for c in range(c1,c2+1):
                        visited.add((r,c))
        return res

# We can also modify the original land matrix to mark visited cells instead of using a separate set. This reduces space complexity.



class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        row,col = len(land),len(land[0])
        res = []
        for i in range(row):
            for j in range(col):
                if land[i][j]==0:continue
                r1,c1,r2,c2 = i,j,i,j
                for r in range(r1,row):
                    if land[r][c1]:r2=r
                    else:break
                for c in range(c1,col):
                    if land[r2][c]:c2=c
                    else:break
                res.append([r1,c1,r2,c2])
                for r in range(r1,r2+1):
                    for c in range(c1,c2+1):
                        land[r][c]=0
        return res