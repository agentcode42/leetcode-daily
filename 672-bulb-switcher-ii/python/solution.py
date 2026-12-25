class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        n = min(n,3)
        m = presses
        if n==1:
            if m==0:return 1
            elif m==1:return 2
            elif m==2:return 2
            else : return 2
        elif n==2:
            if m==0:return 1
            elif m==1:return 3
            elif m==2:return 4
            else : return 4
        else:
            if m==0:return 1
            elif m==1:return 4
            elif m==2:return 7
            else : return 8


# Pure Brute Force solution. We can use DFS to try all possible combinations of button presses. Since the number of bulbs is limited to 3, we can represent the state of the bulbs as a tuple of booleans. We will use a set to store unique states of the bulbs after pressing buttons. The time complexity is O(4^presses) and space complexity is O(4^presses) as well.
class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        states = set()
        n = min(3,n)
        bulbs = [True] * n

        def press_button(bulbs, button):
            n = len(bulbs)
            for i in range(n):
                if button == 1:
                    bulbs[i] = not bulbs[i]
                elif button == 2 and (i + 1) % 2 == 0:
                    bulbs[i] = not bulbs[i]
                elif button == 3 and (i + 1) % 2 == 1:
                    bulbs[i] = not bulbs[i]
                elif button == 4 and i % 3 == 0:
                    bulbs[i] = not bulbs[i]
        def dfs(count):
            if count == presses:
                states.add(tuple(bulbs))
                return
            for button in range(1, 5):
                press_button(bulbs, button)
                dfs(count + 1)
                press_button(bulbs, button)
        dfs(0)
        return len(states)