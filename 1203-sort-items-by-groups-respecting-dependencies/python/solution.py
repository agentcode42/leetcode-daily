class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        groups = defaultdict(list)
        for i in range(n):
            if group[i]==-1:
                group[i]=m
                m+=1
        for i in range(n):
            groups[group[i]].append(i)

        group_graph = defaultdict(set)
        item_graph = defaultdict(list)
        group_indegree = [0]*m
        item_indegree = [0]*n

        for i in range(n):
            for before in beforeItems[i]:
                if group[before]==group[i]:
                    item_graph[before].append(i)
                    item_indegree[i]+=1
                else:
                    g1= group[before]
                    g2 = group[i]
                    if g2 not in group_graph[g1]:
                        group_graph[g1].add(g2)
                        group_indegree[g2]+=1

        def topo(graph,indegree,nodes):
            q = deque()
            result = []
            for node in nodes:
                if indegree[node]==0:
                    q.append(node)
            while q:
                node = q.popleft()
                result.append(node)
                for nei in graph[node]:
                    indegree[nei]-=1
                    if indegree[nei]==0:
                        q.append(nei)
            if len(result)!=len(nodes):
                return []
            return result

        group_order = topo(group_graph,group_indegree,range(m))
        if not group_order and m>0:
            return []

        answer = []
        for g in group_order:
            if not groups[g]:
                continue
            items = topo(item_graph,item_indegree,groups[g])
            if len(items)!=len(groups[g]):
                return []
            answer.extend(items)
        return answer









































































