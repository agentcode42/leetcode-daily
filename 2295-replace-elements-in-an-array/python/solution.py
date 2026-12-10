class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        index = {x:i for i,x in enumerate(nums)}
        for x0,x1 in operations:
            i = index[x0]
            nums[i]=x1
            index[x1]=i
        return nums