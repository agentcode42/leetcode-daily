class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:      
        n = len(nums)
        res = 0
        stack =[]
        for r in range(n+1):
            while stack and (r==n or nums[stack[-1]]<=nums[r]):
                mid = stack.pop()
                l = -1 if not stack else stack[-1]
                res += nums[mid]*(mid-l)*(r-mid)
            stack.append(r)
        
        stack =[]
        for r in range(n+1):
            while stack and (r==n or nums[stack[-1]]>=nums[r]):
                mid = stack.pop()
                l = -1 if not stack else stack[-1]
                res -= nums[mid]*(mid-l)*(r-mid)
            stack.append(r)
        return res
        