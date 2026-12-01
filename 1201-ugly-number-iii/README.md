# 1201. Ugly Number III

[LeetCode Problem Link](https://leetcode.com/problems/ugly-number-iii/)

## Problem Summary

We are given four integers:

- `n`: The position of the ugly number we need to find.
- `a`, `b`, `c`: Three positive integers.

An ugly number in this problem is a positive integer divisible by **at least one** of `a`, `b`, or `c`.

Our task is to find the `n`th ugly number.

### Example

```text
Input: n = 10, a = 2, b = 3, c = 5

Output: 14
```

The ugly numbers in ascending order are:

```text
2, 3, 4, 5, 6, 8, 9, 10, 12, 14, ...
```

The 10th ugly number is `14`.

---

## Intuition

Finding the ugly numbers one by one would be inefficient because the answer can be very large.

Instead of generating every number, we can use **Binary Search on the Answer**.

The key observation is that we can efficiently answer this question:

**How many ugly numbers are there between 1 and x?**

If we can count them efficiently, we can binary search for the smallest `x` for which the count is at least `n`.

There are two important ideas behind this solution:

1. Inclusion-Exclusion Principle to count ugly numbers without duplicates.
2. Binary Search to find the smallest number containing at least `n` ugly numbers.

---

## Approach

### 1. Calculate the LCM values

We first calculate the Least Common Multiple (LCM) of every pair of divisors.

```python
lab = lcm(a,b)
lac = lcm(a,c)
lbc = lcm(b,c)
labc = lcm(lab,c)
```

Why do we need these?

When counting numbers divisible by multiple divisors, we need to identify their overlapping multiples.

For example, consider `a = 2` and `b = 3`.

Numbers divisible by both 2 and 3 must be divisible by:

```text
LCM(2,3) = 6
```

Therefore, every common multiple of 2 and 3 can be counted using:

```python
x // lcm(2,3)
```

Similarly, `labc` represents numbers divisible by all three divisors.

Since `lab = LCM(a,b)`, calculating `LCM(lab,c)` gives the LCM of all three numbers.

### 2. Inclusion-Exclusion Principle

We need to count numbers divisible by at least one of `a`, `b`, or `c`.

A straightforward addition would be:

```python
x // a + x // b + x // c
```

However, this counts numbers divisible by multiple divisors more than once.

We solve this using the Inclusion-Exclusion Principle.

**Step 1: Include individual multiples**

```python
x // a + x // b + x // c
```

This counts all multiples of each divisor independently.

**Step 2: Exclude pairwise overlaps**

```python
- x // lab
- x // lac
- x // lbc
```

We subtract the numbers that were counted in multiple groups.

**Step 3: Include the triple overlap again**

```python
+ x // labc
```

Numbers divisible by all three divisors were initially counted three times and subsequently subtracted three times.

Adding them back once ensures that they contribute exactly one to the final count.

The complete formula is:

```python
count(x) = (
    x // a
    + x // b
    + x // c
    - x // lab
    - x // lac
    - x // lbc
    + x // labc
)
```

### Simulated Inclusion-Exclusion Example

Consider:

```text
a = 2
b = 3
c = 5
x = 30
```

First, count individual multiples:

| Divisor | Multiples up to 30 | Count |
|---|---|---:|
| 2 | 2, 4, 6, ..., 30 | 15 |
| 3 | 3, 6, 9, ..., 30 | 10 |
| 5 | 5, 10, 15, ..., 30 | 6 |

Initial count:

```text
15 + 10 + 6 = 31
```

Now subtract pairwise overlaps:

| Pair | LCM | Count |
|---|---:|---:|
| (2, 3) | 6 | 30 // 6 = 5 |
| (2, 5) | 10 | 30 // 10 = 3 |
| (3, 5) | 15 | 30 // 15 = 2 |

After subtraction:

```text
31 - 5 - 3 - 2 = 21
```

Finally, restore the triple overlap:

```text
LCM(2,3,5) = 30

30 // 30 = 1
```

Final count:

```text
21 + 1 = 22
```

There are actually **22 numbers** between 1 and 30 divisible by at least one of 2, 3, or 5.

This is important: inclusion-exclusion ensures that every qualifying number is counted exactly once, regardless of how many divisors it satisfies.

---

### 3. Binary Search on the Answer

Now that we can count ugly numbers up to any given `x`, we can binary search for the answer.

Our counting function is monotonic:

- If `count(x) < n`, then `x` is too small.
- If `count(x) >= n`, then `x` could be the answer, or there may be a smaller valid answer.

Therefore, we search for the smallest `x` satisfying:

```python
count(x) >= n
```

### Improving the Upper Bound

A common approach is to use:

```python
high = 2 * 10**9
```

This works as a fixed upper boundary under the problem constraints, but it does not use the information we already have.

Instead, we can derive a tighter upper bound:

```python
high = n * min(a,b,c)
```

**Why does this work?**

Let:

```python
m = min(a,b,c)
```

Every positive multiple of `m` is guaranteed to be an ugly number because `m` is one of our three divisors.

The first `n` multiples of `m` are:

```text
m, 2m, 3m, 4m, ..., nm
```

These are all valid ugly numbers.

Therefore, by the time we reach `n * m`, we are guaranteed to have encountered at least `n` ugly numbers.

This proves:

```python
count(n * min(a,b,c)) >= n
```

So our upper boundary is mathematically guaranteed to contain the answer.

**Why is this an improvement?**

A smaller search interval means fewer binary search iterations.

Instead of searching a fixed range that may be much larger than necessary, we use the smallest divisor to calculate a problem-specific upper bound.

The binary search still has logarithmic complexity, but with a tighter initial interval.

---

## Python Solution

```python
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
```

---

## Simulated Binary Search

Consider:

```text
n = 10
a = 2
b = 3
c = 5
```

Our upper boundary becomes:

```text
high = 10 * min(2,3,5)
     = 20
```

We know the answer must be between 1 and 20.

| Iteration | Low | High | Mid | Count(Mid) | Decision |
|---|---:|---:|---:|---:|---|
| 1 | 1 | 20 | 10 | 8 | Too few, move low |
| 2 | 11 | 20 | 15 | 11 | Enough, move high |
| 3 | 11 | 15 | 13 | 10 | Enough, move high |
| 4 | 11 | 13 | 12 | 9 | Too few, move low |
| 5 | 13 | 13 | - | - | Finished |

We finish with:

```text
low = high = 13
```

Wait: this illustrates the importance of checking the example carefully. The 10th ugly number for these inputs is actually **14**, not 13.

Let's calculate the count at 13:

```text
13 // 2 = 6
13 // 3 = 4
13 // 5 = 2

13 // 6 = 2
13 // 10 = 1
13 // 15 = 0
13 // 30 = 0

count(13) = 6 + 4 + 2 - 2 - 1 - 0 + 0
          = 9
```

Therefore, the correct binary search decisions are:

| Iteration | Low | High | Mid | Count(Mid) | Decision |
|---|---:|---:|---:|---:|---|
| 1 | 1 | 20 | 10 | 8 | Move low to 11 |
| 2 | 11 | 20 | 15 | 11 | Move high to 15 |
| 3 | 11 | 15 | 13 | 9 | Move low to 14 |
| 4 | 14 | 15 | 14 | 10 | Move high to 14 |

The search converges to:

```text
14
```

Which is the 10th ugly number.

---

## Complexity Analysis

Let `M = n * min(a,b,c)`.

**Time Complexity: O(log M)**

- Calculating the LCM values takes constant work for a fixed number of divisors.
- Each call to `count(x)` performs a fixed number of arithmetic operations: O(1).
- Binary search takes O(log M) iterations.

**Space Complexity: O(1)**

We only use a fixed number of variables and do not create any additional data structures.

---

## Key Takeaways

1. **Inclusion-Exclusion Principle:** Useful when counting elements that belong to multiple overlapping groups without double-counting.
2. **LCM:** Allows us to count common multiples of multiple divisors efficiently.
3. **Binary Search on Answer:** Instead of generating every ugly number, we search for the smallest value satisfying a monotonic counting condition.
4. **Tighter Search Boundaries:** Using `n * min(a,b,c)` gives us a mathematically guaranteed upper bound instead of relying on a large fixed constant.

The main optimization here is not a complicated data structure or a faster counting algorithm. It comes from recognizing the mathematical structure of the problem and using it to reduce the search space.