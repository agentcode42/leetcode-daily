
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)
        if n>m:return False
        a = 0
        b= 0
        for c in t:
            b = max(a+1,b+1 if b<n and c==s[b] else b)
            if a<n and c==s[a]:
                a+=1
        return b>=n


# Brute force solution that did not work 

# class Solution:
#     def canMakeSubsequence(self, s: str, t: str) -> bool:
#         if len(s)>len(t):
#             return False
#         def isSub(s):
#             i = 0
#             for ch in t:
#                 if i<len(s) and s[i]==ch:
#                     i+=1
#             return i==len(s)
        
#         if isSub(s):return True
#         ava = set(t)
#         for i in range(len(s)):
#             original =s[i]
#             for ch in ava:
#                 if ch == original:
#                     continue
#                 modified = s[:i]+ch+s[i+1:]
#                 if isSub(modified):return True
#         return False

