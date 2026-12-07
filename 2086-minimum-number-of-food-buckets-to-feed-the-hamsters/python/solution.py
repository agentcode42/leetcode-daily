class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        i=res = 0
        while i<n:
            if hamsters[i]=="H":
                if i+1<n and hamsters[i+1]=='.':
                    res+=1
                    i+=2
                elif i>0 and hamsters[i-1]==".":
                    res+=1
                else:
                    return -1
            i+=1
        return res