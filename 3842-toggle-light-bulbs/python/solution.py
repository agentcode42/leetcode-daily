class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        light = [False]*101
        for b in bulbs:
            light[b]= not light[b]
        res = []
        for i in range(101):
            if light[i]:
                res.append(i)
        return res