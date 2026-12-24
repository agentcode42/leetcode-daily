# TLE Solution
class Solution:
    def bulbSwitch(self, n: int) -> int:
        bulb = [False]*n
        for i in range(1,n+1):
            for j in range(i-1,n,i):
                bulb[j]=not bulb[j]
        return sum(bulb)



# Working solution 
class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(sqrt(n))

