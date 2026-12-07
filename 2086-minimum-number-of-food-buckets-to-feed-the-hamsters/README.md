# 2086. Minimum Number of Food Buckets to Feed the Hamsters

**LeetCode Problem:** [2086. Minimum Number of Food Buckets to Feed the Hamsters](https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/)

**Difficulty:** Medium

## Problem Summary

We are given a string `hamsters` consisting of:
- `H` representing a hamster.
- `.` representing an empty position.

We need to place the minimum number of food buckets (`B`) so that every hamster has at least one bucket in an adjacent position (left or right).

A bucket can feed multiple hamsters if they are adjacent to it.

If it is impossible to feed every hamster, return `-1`.

## Intuition

The key observation is that we should **prefer placing a bucket to the right of the current hamster whenever possible**.

Why?

Consider:

```text
H.H
```

Placing a bucket in the middle feeds both hamsters.

```text
H B H
```

Only one bucket is required.

If we instead place a bucket to the left of the first hamster, we would still need another bucket for the second hamster.

Therefore, our greedy strategy is:

1. Try placing a bucket to the right.
2. If the right position is unavailable, check whether a bucket can be placed on the left.
3. If neither side is available, return `-1`.

## Approach: Greedy + Two Pointers (While Loop)

We use a `while` loop because we need control over how many positions we process.

Maintain:
- `i`: Current index.
- `res`: Number of buckets placed.

For every hamster:

**Case 1: Right position is empty**

If `i + 1` is within bounds and `hamsters[i + 1] == '.'`, place a bucket there.

Increment `res` and move `i` forward by 2.

Why move by 2?

The next position already contains the bucket we placed. We can skip it because it can also feed the next hamster.

**Case 2: Right position is unavailable, but left position is empty**

If the right position cannot be used, check whether the left position is empty.

Place a bucket on the left and increment `res`.

We do not need to skip the next position in this case.

**Case 3: Neither side is available**

If neither side contains an empty position that can accommodate a bucket, the current hamster cannot be fed.

Return `-1`.

## Python Solution

```python
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        i = res = 0

        while i < n:
            if hamsters[i] == "H":
                if i + 1 < n and hamsters[i + 1] == '.':
                    res += 1
                    i += 2

                elif i > 0 and hamsters[i - 1] == '.':
                    res += 1

                else:
                    return -1

            i += 1

        return res
```

## C Solution

```c
int minimumBuckets(char* hamsters) {
    int n = strlen(hamsters);
    int i = 0;
    int res = 0;

    while (i < n) {
        if (hamsters[i] == 'H') {
            if ((i + 1 < n) && (hamsters[i + 1] == '.')) {
                res += 1;
                i += 2;
            }
            else if ((i > 0) && (hamsters[i - 1] == '.')) {
                res += 1;
            }
            else {
                return -1;
            }
        }

        i += 1;
    }

    return res;
}
```

## Example Walkthrough

**Example 1:**

```text
hamsters = "H.H"
```

- Index 0: Current character is `H`.
- Right position is empty, so place a bucket.
- Increment `res` and skip the bucket position.
- Index 2: Current character is `H`.
- Its left position already contains a bucket, so it is already fed.

Result:

```text
1
```

**Example 2:**

```text
hamsters = ".H.H."
```

- First hamster: Place a bucket to its right.
- Skip the bucket position.
- Second hamster: Its left position already contains a bucket.

Result:

```text
1
```

**Example 3:**

```text
hamsters = "HHH"
```

The first hamster has no empty adjacent position.

Result:

```text
-1
```

## Complexity Analysis

Let `n` be the length of the input string.

| Complexity | Value | Explanation |
|---|---|---|
| Time | O(n) | Every position is processed at most once |
| Space | O(1) | Only two variables are used |

## Key Takeaway

The important part of this greedy solution is the decision to prioritize the right side.

By placing a bucket to the right whenever possible, we give the next hamster an opportunity to share that bucket.

Using a `while` loop makes the implementation convenient because we can skip an already-handled bucket position with `i += 2`.

The solution works in both Python and C without modifying the input string or using any additional data structure.