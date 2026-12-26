# [3842. Toggle Light Bulbs](https://leetcode.com/problems/toggle-light-bulbs/)

## Problem Overview

We are given an array `bulbs`, where each number represents a bulb that needs to be toggled.

Initially, all bulbs are OFF.

Whenever a bulb number appears:
- If the bulb is OFF, turn it ON.
- If the bulb is ON, turn it OFF.

Return the numbers of all bulbs that remain ON, in ascending order.

## Approach: Boolean Array (Simulation)

The key observation is that **a bulb's final state depends on how many times it appears in the input.**

- Appears an even number of times → OFF.
- Appears an odd number of times → ON.

Instead of maintaining a frequency counter, we can directly simulate the toggling process using a Boolean array.

### Python Solution

```python
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        light = [False] * 101

        for b in bulbs:
            light[b] = not light[b]

        res = []

        for i in range(101):
            if light[i]:
                res.append(i)

        return res
```

### C Solution

```c
/**
 * Note: The returned array must be malloced,
 * assume caller calls free().
 */
int* toggleLightBulbs(int* bulbs, int bulbsSize, int* returnSize) {
    bool light[101] = {false};

    for(int i = 0; i < bulbsSize; i++) {
        light[bulbs[i]] = !light[bulbs[i]];
    }

    int* res = malloc(101 * sizeof(int));
    int count = 0;

    for(int i = 0; i < 101; i++) {
        if(light[i])
            res[count++] = i;
    }

    *returnSize = count;
    return res;
}
```

## Example Walkthrough

Consider:

```python
bulbs = [2, 1, 2, 3, 1, 2]
```

We process each bulb by reversing its current state.

| Bulb | State after toggling |
|---|---|
| 2 | ON |
| 1 | ON |
| 2 | OFF |
| 3 | ON |
| 1 | OFF |
| 2 | ON |

At the end:

- Bulb 1 is OFF because it appeared twice.
- Bulb 2 is ON because it appeared three times.
- Bulb 3 is ON because it appeared once.

The remaining ON bulbs are:

```python
[2, 3]
```

## Complexity Analysis

Let `n` be the length of the input array.

| Operation | Complexity |
|---|---|
| Initialize Boolean array | O(101) |
| Process all bulbs | O(n) |
| Collect remaining ON bulbs | O(101) |

- **Time Complexity:** O(n + 101), effectively O(n).
- **Space Complexity:** O(101), effectively O(1).

The Boolean array has a fixed size of 101, independent of the input size.

## Key Takeaway

We don't need to count how many times each bulb appears. We only need to know whether it appears an odd or even number of times.

A Boolean array makes this easy because every occurrence simply reverses the current state.

This is a useful pattern for problems involving toggling, alternating states, and odd/even occurrence tracking.