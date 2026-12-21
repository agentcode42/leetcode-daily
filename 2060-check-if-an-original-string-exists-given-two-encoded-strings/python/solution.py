class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n = len(s1)
        m = len(s2)
        @cache
        def dfs(i,j,diff):
            if i==n and j==m:
                return diff==0
            
            if i<n and s1[i].isdigit():
                num = 0
                for k in range(i,min(i+3,n)):
                    if not s1[k].isdigit():
                        break
                    num  = num*10 + int(s1[k])
                    if dfs(k+1,j,diff+num):
                        return True
            if j<m and s2[j].isdigit():
                num = 0
                for k in range(j,min(j+3,m)):
                    if not s2[k].isdigit():
                        break
                    num  = num*10 + int(s2[k])
                    if dfs(i,k+1,diff-num):
                        return True
            
            if diff>0 and j<m and s2[j].isalpha():
                if dfs(i,j+1,diff-1):return True
            if diff<0 and i<n and s1[i].isalpha():
                if dfs(i+1,j,diff+1):return True
            if diff==0 and i<n and j<m:
                if s1[i].isalpha() and s2[j].isalpha():
                    if s1[i]==s2[j]:
                        return dfs(i+1,j+1,0)
            return False
        return dfs(0,0,0)
















class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        # 1. Early return on trailing letter mismatch (and trim matching suffix)
        a, b = len(s1) - 1, len(s2) - 1
        while a >= 0 and b >= 0 and s1[a].isalpha() and s2[b].isalpha():
            if s1[a] != s2[b]:
                return False
            a -= 1
            b -= 1
        s1, s2 = s1[:a + 1], s2[:b + 1]
        n, m = len(s1), len(s2)

        # 2. Precompute exact min/max remaining length from every index
        def get_bounds(s: str):
            L = len(s)
            mn = [0] * (L + 1)
            mx = [0] * (L + 1)
            for idx in range(L - 1, -1, -1):
                if s[idx].isalpha():
                    mn[idx] = 1 + mn[idx + 1]
                    mx[idx] = 1 + mx[idx + 1]
                else:
                    lo, hi, num = float('inf'), 0, 0
                    for k in range(idx, min(idx + 3, L)):
                        if not s[k].isdigit():
                            break
                        num = num * 10 + int(s[k])
                        lo = min(lo, num + mn[k + 1])
                        hi = max(hi, num + mx[k + 1])
                    mn[idx], mx[idx] = lo, hi
            return mn, mx

        min1, max1 = get_bounds(s1)
        min2, max2 = get_bounds(s2)

        @cache
        def dfs(i: int, j: int, diff: int) -> bool:
            if diff + min1[i] > max2[j] or diff + max1[i] < min2[j]:
                return False

            if i == n and j == m:
                return diff == 0

            
            if diff <= 0 and i < n and s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True
                return False

            if diff >= 0 and j < m and s2[j].isdigit():
                num = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True
                return False

            if diff > 0 and j < m and s2[j].isalpha():
                return dfs(i, j + 1, diff - 1)
            if diff < 0 and i < n and s1[i].isalpha():
                return dfs(i + 1, j, diff + 1)
            if diff == 0 and i < n and j < m and s1[i] == s2[j]:
                return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)