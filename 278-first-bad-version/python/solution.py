# This is Brute Force solution. We can do better using Binary Search.
class Solution:
    def firstBadVersion(self, n: int) -> int:
        for i in range(1,n+1):
            if isBadVersion(i):
                return i
        return n


# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        low,high = 1,n
        while low<high:
            mid = (low+high)//2
            if isBadVersion(mid):
                high = mid
            else:
                low = mid+1
        return low
