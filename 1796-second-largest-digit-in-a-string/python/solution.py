class Solution:
    def secondHighest(self, s: str) -> int:
        nums = [-1]*10
        for c in s:
            if c.isdigit():
                n = int(c)
                nums[n]=n
        count = 0
        for i in reversed(nums):
            if i>-1:
                count+=1
                if count>1:
                    return i
        return -1


class Solution:
    def secondHighest(self, s: str) -> int:
        first,second = -1,-1
        for c in s:
            if c.isdigit():
                n = int(c)
                if n>first:
                    second = first
                    first = n
                elif second<n<first:
                    second = n
        return second