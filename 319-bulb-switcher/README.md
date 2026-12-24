# [319. Bulb Switcher](https://leetcode.com/problems/bulb-switcher/)

## Problem Overview

There are `n` bulbs, initially turned off.

We perform `n` rounds of toggling:

- Round 1: Toggle every bulb.
- Round 2: Toggle every second bulb.
- Round 3: Toggle every third bulb.
- Continue until round `n`, where only the nth bulb is toggled.

A toggle changes a bulb's state:
- ON becomes OFF.
- OFF becomes ON.

Return the number of bulbs that remain ON after all rounds.

## 1. Brute Force Approach (TLE)

The first approach is to simulate the entire process.

We create a boolean array where every bulb starts as `False` (OFF).

For every round `i`, we toggle every `i-th` bulb.

```python
class Solution:
    def bulbSwitch(self, n: int) -> int:
        bulb = [False] * n

        for i in range(1, n + 1):
            for j in range(i - 1, n, i):
                bulb[j] = not bulb[j]

        return sum(bulb)
```

### How it works

Consider `n = 5`.

Initially:

| Bulb | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Initial | OFF | OFF | OFF | OFF | OFF |

After each round:

| Round | Bulbs toggled |
|---|---|
| 1 | 1, 2, 3, 4, 5 |
| 2 | 2, 4 |
| 3 | 3 |
| 4 | 4 |
| 5 | 5 |

Final state:

| Bulb | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Final | ON | OFF | OFF | ON | OFF |

Only bulbs 1 and 4 remain ON.

The problem with this approach is that we repeatedly simulate every toggle, even though we only need the final number of ON bulbs.

### Complexity

- **Time:** \(O(n \log n)\), because we perform approximately \(n(1 + 1/2 + 1/3 + \dots + 1/n)\) toggles.
- **Space:** \(O(n)\), for the boolean array.

This approach results in TLE for large inputs.

---

## 2. Mathematical Observation

Instead of simulating the toggles, let's understand why a bulb ends up ON or OFF.

**A bulb is toggled once for every divisor of its position.**

For example, consider bulb number 6.

Its divisors are:

`1, 2, 3, 6`

That means bulb 6 is toggled during rounds 1, 2, 3, and 6.

Starting OFF:

| Round | State |
|---|---|
| Initial | OFF |
| 1 | ON |
| 2 | OFF |
| 3 | ON |
| 6 | OFF |

It gets toggled 4 times, so it finishes OFF.

Now consider bulb number 9.

Its divisors are:

`1, 3, 9`

It gets toggled 3 times.

Starting OFF:

| Round | State |
|---|---|
| Initial | OFF |
| 1 | ON |
| 3 | OFF |
| 9 | ON |

It finishes ON.

So we have an important observation:

- Even number of divisors = bulb ends OFF.
- Odd number of divisors = bulb ends ON.

The question now becomes:

**Which numbers have an odd number of divisors?**

## 3. Why Do Perfect Squares Matter?

Normally, divisors come in pairs.

Let's take 12:

| Divisor | Pair |
|---|---|
| 1 | 12 |
| 2 | 6 |
| 3 | 4 |

Every divisor has another divisor that pairs with it to produce 12.

So 12 has 6 divisors, an even number.

Now consider 9:

| Divisor | Pair |
|---|---|
| 1 | 9 |
| 3 | 3 |

Here, something different happens.

The divisor 3 pairs with itself.

It doesn't have a separate partner.

This happens because:

\[
3 \times 3 = 9
\]

And this is exactly what makes perfect squares special.

For a perfect square, one divisor is its own partner (the square root).

Therefore:

- Non-perfect squares have divisors in distinct pairs.
- Perfect squares have one divisor that pairs with itself.

That means perfect squares have an odd number of divisors.

**Only perfect squares leave their corresponding bulbs ON.**

## 4. Why Does Square Root Give the Answer?

Now we know that the bulbs remaining ON correspond to perfect squares.

For example, if `n = 10`, the perfect squares not exceeding 10 are:

`1, 4, 9`

There are 3 of them.

If `n = 25`, they are:

`1, 4, 9, 16, 25`

There are 5 of them.

The perfect squares are:

\[
1^2, 2^2, 3^2, \dots, k^2
\]

We need the largest integer `k` satisfying:

\[
k^2 \leq n
\]

Taking the square root:

\[
k \leq \sqrt{n}
\]

Therefore, the number of perfect squares from 1 through `n` is:

\[
\boxed{\lfloor \sqrt{n} \rfloor}
\]

This is why the square root gives the answer.

We aren't using square root as a shortcut without reason. We are counting how many perfect squares exist up to `n`.

---

## 5. Optimized Solution

### Python

```python
from math import sqrt

class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(sqrt(n))
```

### C

```c
int bulbSwitch(int n) {
    return sqrt(n);
}
```

### Complexity

| Complexity | Brute Force | Optimized |
|---|---|---|
| Time | \(O(n\log n)\) | \(O(1)\) |
| Space | \(O(n)\) | \(O(1)\) |

The optimized solution doesn't simulate any rounds or store any bulb states. It directly counts the perfect squares.

**Note:** `sqrt(n)` returns a floating-point value. For LeetCode's integer constraints, converting it to an integer works here. An integer square-root implementation can be used when exact integer arithmetic is required for larger values.

---

## Final Takeaway

The interesting part of this problem isn't the square root operation itself. It's recognizing the relationship between toggles and divisors.

1. Every bulb is toggled once for each of its divisors.
2. Divisors normally appear in pairs.
3. Perfect squares have one unpaired divisor: their square root.
4. Therefore, only perfect-square positions remain ON.
5. Counting perfect squares up to `n` gives `floor(sqrt(n))`.

Sometimes, understanding what happens to each element is more useful than simulating every operation.