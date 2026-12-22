class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = Counter(s)
        c = sorted(count.values(),reverse =True)
        return len(s)-sum(c[:k])