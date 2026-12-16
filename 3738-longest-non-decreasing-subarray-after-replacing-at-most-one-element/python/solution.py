class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n==1:return 1
        prefix = [1]*n
        suffix = [1]*n
        res = 1
        for i in range(1,n):
            if nums[i]>=nums[i-1]:
                prefix[i]=prefix[i-1]+1
            res =max(prefix[i],res)
        for i in range(n-2,-1,-1):
            if nums[i]<=nums[i+1]:
                suffix[i]=suffix[i+1]+1
        
        res = max(res,suffix[1]+1)
        res = max(res,prefix[-2]+1)
        for i in range(1,n-1):
            if nums[i-1]<=nums[i+1]:
                res = max(res,prefix[i-1]+suffix[i+1]+1)
            else:
                res = max(res,prefix[i-1]+1,suffix[i+1]+1)
        return res