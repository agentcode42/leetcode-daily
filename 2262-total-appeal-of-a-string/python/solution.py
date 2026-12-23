class Solution:
    def appealSum(self, s: str) -> int:
        n =len(s)
        res = 0
        last = [-1]*26
        for i in range(n):
            c = ord(s[i])-ord('a')
            res+= (i-last[c])*(n-i)
            last[c]=i
        return res