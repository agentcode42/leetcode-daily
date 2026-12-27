# [3894. Traffic Signal Color](https://leetcode.com/problems/traffic-signal-color/)

## Problem Overview

We are given an integer `timer` representing the current timer value of a traffic signal.

We need to determine the traffic signal color based on the following conditions:

- If `timer == 0`, return `"Green"`.
- If `timer == 30`, return `"Orange"`.
- If `30 < timer <= 90`, return `"Red"`.
- For any other value, return `"Invalid"`.

## Approach: Conditional Statements

This problem can be solved using simple `if-elif-else` conditions.

We check the conditions in order:

1. First, check whether the timer is exactly `0`. If so, return `"Green"`.
2. Next, check whether the timer is exactly `30`. If so, return `"Orange"`.
3. Then, check whether the timer is greater than `30` and less than or equal to `90`. If so, return `"Red"`.
4. If none of these conditions are satisfied, return `"Invalid"`.

The important part is the boundary condition:

`30 < timer <= 90`

This means:
- `30` is not included because it already represents Orange.
- `90` is included and represents Red.
- Values below `30` or above `90`, except the specifically defined values, are Invalid.

There is no need for loops, arrays, or additional variables. We only need to evaluate the given conditions.

## Python Solution

```python
class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif 30 < timer <= 90:
            return "Red"
        else:
            return "Invalid"
```

## C Solution

```c
char* trafficSignal(int timer) {
    if (timer == 0)
        return "Green";
    else if (timer == 30)
        return "Orange";
    else if ((30 < timer) && (timer <= 90))
        return "Red";
    else
        return "Invalid";
}
```

In C, we use the logical AND operator `&&` to combine the two conditions.

Unlike Python, C does not support chained comparisons such as `30 < timer <= 90`, so both comparisons must be written separately.

## Complexity Analysis

**Time Complexity: O(1)**

We perform a fixed number of comparisons regardless of the input value.

**Space Complexity: O(1)**

No additional data structures or variables are required.

## Key Takeaway

This is a straightforward conditional logic problem.

The main thing to understand is how to handle inclusive and exclusive boundaries correctly.

- `<` means strictly less than.
- `<=` means less than or equal to.
- `&&` in C means both conditions must be true.

Sometimes the simplest problems are good practice for writing clean conditions and avoiding boundary mistakes.