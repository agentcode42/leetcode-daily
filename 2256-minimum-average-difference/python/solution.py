class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n= len(nums)
        total = sum(nums)
        left,min_avg,res = 0,float('inf'),0
        for i,x in enumerate(nums):
            left+=x
            avg = abs(left//(i+1) - (total-left)//(max(n-1-i,1)))
            if avg<min_avg:
                min_avg=avg
                res = i
        return res