class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        def find(x):
            if parent[x]==x:return x
            parent[x] = find(parent[x])
            return parent[x]
        
        friends = [1<<j for j in range(n)]
        banned = [0]*n
        for x,y in restrictions:
            banned[x] = banned[x]|1<<y
            banned[y] = banned[y]|1<<x
        
        res = []
        for u,v in requests:
            u,v = find(u),find(v)
            ok = not friends[u]& banned[v]
            if ok:
                parent[v]=u
                friends[u]|=friends[v]
                banned[u]|=banned[v]
            res.append(ok)
        return res
