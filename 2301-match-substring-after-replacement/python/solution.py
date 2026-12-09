class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        m = len(sub)
        adj = defaultdict(set)
        for p in mappings:
            adj[p[0]].add(p[1])
        for i in range(n-m+1):
            for j in range(m):
                if s[i+j]!=sub[j] and s[i+j] not in adj[sub[j]]:
                    break
            else:
                return True
        return False