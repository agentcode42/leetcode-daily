class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        def find(x):
            while parent[x]!=x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        
        for a,b in pairs:
            pa,pb = find(a),find(b)
            if pa!=pb:
                parent[pb]=pa

        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)
        
        chars = list(s)
        for idxs in groups.values():
            letters = sorted(chars[i] for i in idxs)
            for i, ch in zip(idxs,letters):
                chars[i]=ch
        return "".join(chars)

























        
