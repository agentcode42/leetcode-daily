class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        lab = lcm(a,b)
        lac = lcm(a,c)
        lbc = lcm(b,c)
        labc = lcm(lab,c)
        
        def count(x):
            res = x//a + x//b + x//c -x//lab -x//lac -x//lbc + x//labc
            return res
        
        low,high = 1, n*min(a,b,c)
        while low<high:
            mid = (low+high)//2
            if count(mid)>=n:
                high = mid
            else:
                low = mid+1
        return low