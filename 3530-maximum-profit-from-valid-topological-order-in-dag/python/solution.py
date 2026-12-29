class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        indegree = [0]*n
        for u,v in edges:
            indegree[v]|=(1<<u)
        @cache
        def dfs(mask):
            if mask==(1<<n)-1:
                return 0
            pos = mask.bit_count()+1
            res = 0
            for node in range(n):
                bit = 1<<node
                if mask&bit:
                    continue
                if (indegree[node]&mask == indegree[node]):
                    new_mask = mask|bit
                    profit = score[node]*pos + dfs(new_mask)
                    res = max(profit,res)
            return res
        return dfs(0)



#brute force solution
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        graph = [[] for _ in range(n)]
        indegree = [0]*n
        for u,v in edges:
            graph[u].append(v)
            indegree[v]+=1
        
        visited =  [False]*n
        ans = float('-inf')
        def dfs(pos,profit):
            nonlocal ans
            if pos ==n+1:
                ans = max(ans,profit)
                return 
            for node in range(n):
                if not visited[node] and indegree[node]==0:
                    visited[node]=True
                    for nei in graph[node]:
                        indegree[nei]-=1
                    dfs(pos+1,profit+score[node]*pos)
                    for nei in graph[node]:
                        indegree[nei]+=1
                    visited[node]=False
        dfs(1,0)
        return ans