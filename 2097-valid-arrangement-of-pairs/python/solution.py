class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)
        for s,e in pairs:
            graph[s].append(e)
            outdegree[s]+=1
            indegree[e]+=1
        
        start = pairs[0][0]
        for node in outdegree:
            if outdegree[node]>indegree[node]:
                start = node
                break
        path = []
        stack = [start]
        while stack:
            node = stack[-1]
            if graph[node]:
                nxt = graph[node].pop()
                stack.append(nxt)
            else:
                path.append(stack.pop())
                
        path.reverse()

        return [[path[i],path[i+1]] for i in range(len(path)-1)]




class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)
        for s,e in pairs:
            graph[s].append(e)
            outdegree[s]+=1
            indegree[e]+=1
        
        start = pairs[0][0]
        for node in outdegree:
            if outdegree[node]>indegree[node]:
                start = node
                break
        path = []
        def dfs(node):
            while graph[node]:
                nxt =graph[node].pop()
                dfs(nxt)
            path.append(node)
        
        dfs(start)
        path.reverse()

        return [[path[i],path[i+1]] for i in range(len(path)-1)]










































