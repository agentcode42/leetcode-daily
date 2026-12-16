class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        mx1, mx2 = 0, 0

        for n in nums:
            x = abs(n)

            if x > mx1:
                mx2 = mx1
                mx1 = x
            elif x > mx2:
                mx2 = x

        return mx1 * mx2 * (10**5)
