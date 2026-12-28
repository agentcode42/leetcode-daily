

# the working solutions 
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0]*(n+1)
        for i,v in enumerate(lights):
            if v==0:continue
            l = max(0,i-v)
            r = min(n-1,i+v)
            diff[l]+=1
            diff[r+1]-=1
        
        
        res = 0
        count = 0
        prefix = 0
        for i in range(n):
            prefix+=diff[i]
            if prefix==0:
                count+=1
            else:
                res+=(count+2)//3
                count = 0
        res+=(count+2)//3
        return res



# bruteforce solution that does TLE for this 
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        road = [0]*n
        for i,v in enumerate(lights):
            if v==0:continue
            for j in range(max(0,i-v),min(n-1,i+v)+1):
                road[j]=1
        res = 0
        count = 0
        for i in road:
            if i==0:
                count+=1
            else:
                res+= (count+2)//3
                count = 0
        res+=(count+2)//3
        return res
