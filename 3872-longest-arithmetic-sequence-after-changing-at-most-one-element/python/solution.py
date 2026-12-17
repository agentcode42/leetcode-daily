class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        prefix = [[1,0] for _ in range(n)] # length, diff
        suffix = [[1,0] for _ in range(n)]
        res = 1
        for i in range(1,n):
            diff = nums[i]-nums[i-1]
            if prefix[i-1][1]==diff:
                prefix[i][0]=prefix[i-1][0]+1
                prefix[i][1]=diff
            else:
                prefix[i]=[2,diff]
            res =max(res,prefix[i][0])
        if res==n:
            return res
        res+=1
        for i in range(n-2,-1,-1):
            diff = nums[i+1]-nums[i]
            if suffix[i+1][1]==diff:
                suffix[i][0]=suffix[i+1][0]+1
                suffix[i][1]=diff
            else:
                suffix[i]=[2,diff]
        
        for i in range(1,n-1):
            d = nums[i+1]-nums[i-1]
            if d%2!=0:continue
            diff = d//2
            if prefix[i-1][1]==diff:
                res = max(res,prefix[i-1][0]+2)
            if suffix[i+1][1]==diff:
                res = max(res,suffix[i+1][0]+2)
            if prefix[i-1][1]==suffix[i+1][1]==diff:
                res = max(res,prefix[i-1][0]+suffix[i+1][0]+1)
        return res

