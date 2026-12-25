# [672. Bulb Switcher II](https://leetcode.com/problems/bulb-switcher-ii/)

## Problem

There are `n` bulbs, all initially ON, and four buttons:

1. **Button 1:** Flip every bulb.
2. **Button 2:** Flip bulbs with even labels: 2, 4, 6, and so on.
3. **Button 3:** Flip bulbs with odd labels: 1, 3, 5, and so on.
4. **Button 4:** Flip bulbs whose labels are `1, 4, 7, 10, ...` (labels of the form `3k + 1`).

We must press exactly `presses` buttons. Any button can be pressed more than once. Return the number of different final bulb configurations.

A bulb's status is either `1` (ON) or `0` (OFF).

## 1. Understanding the problem

We are not counting button sequences. We are counting **unique final configurations**.

For example, pressing Button 1 and then Button 2 produces the same final configuration as pressing Button 2 and then Button 1. The order does not matter because each button only flips bulbs, and flipping operations commute.

Pressing the same button twice also cancels its effect:

```text
ON -> OFF -> ON
```

However, the problem requires **exactly** `presses` operations. We cannot simply delete two repeated presses; we must account for them when deciding whether a configuration is reachable with the required number of presses.

## 2. Brute-force idea

A first idea is to generate every possible sequence of button presses:

- At each press, choose one of the four buttons.
- Apply its effect to the bulbs.
- After exactly `presses` operations, save the resulting configuration in a set.
- Return the size of the set.

The set removes duplicate configurations that are produced by different sequences.

There are `4^presses` possible sequences, though, so this approach becomes expensive when `presses` is large. We can do much better by noticing that we do not need to represent every bulb.

## 3. Reducing the number of bulbs

Look at which bulbs each button flips. The pattern of button effects repeats every six bulbs:

- Buttons 2 and 3 distinguish even and odd labels, so their patterns repeat every 2 bulbs.
- Button 4 selects every third bulb, so its pattern repeats every 3 bulbs.
- Button 1 flips every bulb.

The combined pattern therefore repeats every `LCM(2, 3) = 6` bulbs.

We can reduce the representation even further: **the first three bulb statuses determine every other bulb status**.

Let the first three bulb statuses be:

```text
bulb 1 = a
bulb 2 = b
bulb 3 = c
```

The next three statuses must be:

```text
bulb 4 = a XOR b XOR c
bulb 5 = c
bulb 6 = b
```

Then the same six-position pattern repeats:

```text
bulbs:  1  2  3      4        5  6      7  8  9      10       11 12
status: a  b  c   a^b^c      c  b      a  b  c    a^b^c      c  b
```

So knowing the first three bulbs is enough to determine the entire configuration. If `n` is smaller than 3, we only need the first `n` bulbs.

That is why we can write:

```python
n = min(n, 3)
```

With at most three representative bulbs, there are at most `2^3 = 8` possible configurations.

## 4. Using the number of presses

Each button either contributes its flipping effect an odd number of times or an even number of times:

- An even number of presses has no net effect.
- An odd number of presses has the same effect as pressing that button once.

So, for the final configuration, we only need to know whether each button's press count is odd or even.

But we must still satisfy the exact press count. If we add two presses of the same button, the final configuration does not change. Therefore, once a button-count pattern can be performed in `k` presses, it can also be performed in `k + 2`, `k + 4`, and so on.

This lets us divide the problem into four cases: `presses` equal to 0, 1, 2, or at least 3.

## 5. Counting the reachable configurations

### Case 1: `presses == 0`

No button is pressed, so only the initial configuration is possible.

```text
111
```

Answer: `1`.

### Case 2: `presses == 1`

We can press any one of the four buttons.

For three representative bulbs, the results are:

| Choice | Result |
|---|---|
| Initial state | `111` |
| Button 1 | `000` |
| Button 2 | `101` |
| Button 3 | `010` |
| Button 4 | `011` |

For one or two bulbs, some of these results become identical because we are looking at fewer bulb positions.

| Number of bulbs | Different configurations |
|---|---:|
| 1 | 2 |
| 2 | 3 |
| 3 or more | 4 |

### Case 3: `presses == 2`

We can press the same button twice, which returns us to the initial state, or press two different buttons.

For three representative bulbs, the seven reachable configurations are:

```text
111  (press the same button twice)
010
101
100
000
001
110
```

The configuration `011` is not reachable in exactly two presses. Therefore, there are seven different configurations.

For fewer bulbs, the counts are:

| Number of bulbs | Different configurations |
|---|---:|
| 1 | 2 |
| 2 | 4 |
| 3 or more | 7 |

### Case 4: `presses >= 3`

With three representative bulbs, there are only eight possible configurations in total.

All eight can be reached in three presses. For an odd number of presses, we can use an odd number of presses for one or three buttons. For an even number of presses, we can use two or four buttons an odd number of times. The corresponding button effects cover all eight configurations.

Any additional presses can be added in pairs of the same button, without changing the final state. Therefore, all eight configurations remain reachable for every `presses >= 3`.

For fewer bulbs, the total number of possible configurations is smaller.

| Number of bulbs | Different configurations |
|---|---:|
| 1 | 2 |
| 2 | 4 |
| 3 or more | 8 |

## 6. Final lookup table

Combining the cases gives us the complete answer:

| Bulbs | 0 presses | 1 press | 2 presses | 3 or more presses |
|---|---:|---:|---:|---:|
| 1 | 1 | 2 | 2 | 2 |
| 2 | 1 | 3 | 4 | 4 |
| 3 or more | 1 | 4 | 7 | 8 |

We do not need to simulate the button presses. We can directly return the answer using these cases.

## 7. Python solution

```python
class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        n = min(n, 3)
        m = presses

        if n == 1:
            if m == 0:
                return 1
            elif m == 1:
                return 2
            elif m == 2:
                return 2
            else:
                return 2

        elif n == 2:
            if m == 0:
                return 1
            elif m == 1:
                return 3
            elif m == 2:
                return 4
            else:
                return 4

        else:
            if m == 0:
                return 1
            elif m == 1:
                return 4
            elif m == 2:
                return 7
            else:
                return 8
```

## 8. C solution

```c
int flipLights(int n, int presses) {
    if (n > 3) n = 3;

    int m = presses;

    if (n == 1) {
        if (m == 0) return 1;
        else if (m == 1) return 2;
        else if (m == 2) return 2;
        return 2;
    }
    else if (n == 2) {
        if (m == 0) return 1;
        else if (m == 1) return 3;
        else if (m == 2) return 4;
        return 4;
    }
    else {
        if (m == 0) return 1;
        else if (m == 1) return 4;
        else if (m == 2) return 7;
        return 8;
    }
}
```

## 9. Complexity analysis

Both solutions use a fixed number of comparisons and return a value from the lookup table.

- **Time complexity:** `O(1)`
- **Space complexity:** `O(1)`

## 10. Takeaways

1. Different button sequences can produce the same final configuration, so we count unique states rather than sequences.
2. The order of button presses does not affect the final result.
3. Pressing the same button twice cancels its effect, but we must still satisfy the exact number of presses.
4. The button-effect pattern repeats every six bulbs.
5. The first three bulb statuses determine all the remaining bulb statuses, so we only need to represent at most three bulbs.
6. There are at most eight representative configurations, and the exact press count leads to only four cases: 0, 1, 2, or at least 3 presses.

The main challenge in this problem is finding the reductions. Once we recognize that three bulbs are enough to represent the entire room, the solution becomes a small case analysis instead of a brute-force search.
