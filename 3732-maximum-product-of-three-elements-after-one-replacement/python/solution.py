# 3732. Maximum Product of Three Elements After One Replacement

[LeetCode Problem](https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/)

## Problem Summary

We are given an integer array `nums`. We can replace exactly one element with any integer satisfying the problem's constraints.

Our goal is to maximize the product of three elements after performing the replacement.

The key observation is that we do not need to actually perform the replacement or sort the array. We only need to identify the two elements with the largest absolute values.

## Intuition

Since we can replace one element with the maximum allowed value, we should use that replacement to maximize the product.

The maximum replacement value is:

```python
10**5
```

To maximize the product of three elements, we need to maximize the absolute value of the product of the other two elements.

This means that the signs of the original elements do not matter when selecting those two elements. We only care about their absolute values.

For example:

```python
nums = [-10, 5, -8, 3]
```

Their absolute values are:

```text
10, 5, 8, 3
```

The two largest absolute values are `10` and `8`.

We replace another element with `100000`, giving us:

```text
10 * 8 * 100000 = 8000000
```

Therefore, we only need to find the two largest absolute values in the array.

## Approach: Single Pass

Instead of sorting the array, we can maintain two variables:

- `mx1`: The largest absolute value encountered so far.
- `mx2`: The second-largest absolute value encountered so far.

Initially, both are zero:

```python
mx1, mx2 = 0, 0
```

For every element:

1. Calculate its absolute value using `abs(n)`.
2. If it is greater than `mx1`, it becomes the new largest value.
3. Before updating `mx1`, move its previous value into `mx2`.
4. Otherwise, if it is greater than `mx2`, update `mx2`.

After processing the entire array, the answer is:

```python
mx1 * mx2 * 100000
```

## Important Detail: Why Update mx2 Before mx1?

This is an important part of the implementation.

Consider:

```python
if x > mx1:
    mx2 = mx1
    mx1 = x
```

We must update `mx2` first because we need the **previous value of mx1** to become the new second-largest value.

For example, suppose:

```text
mx1 = 10
mx2 = 8
x   = 15
```

When we encounter `15`, it becomes the new largest value.

But the previous largest value, `10`, must now become the second-largest value.

Correct update:

```python
mx2 = mx1  # mx2 becomes 10
mx1 = x    # mx1 becomes 15
```

The result is:

```text
mx1 = 15
mx2 = 10
```

If we updated `mx1` first:

```python
mx1 = x
mx2 = mx1
```

Both variables would become `15`, and we would lose the previous largest value.

Therefore, **the order of these two assignments is essential.**

## Python Solution

```python
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        mx1, mx2 = 0, 0

        for n in nums:
            x = abs(n)

            if x > mx1:
                mx2 = mx1
                mx1 = x
            elif x > mx2:
                mx2 = x

        return mx1 * mx2 * (10**5)
```

## C Solution

```c
long long maxProduct(int* nums, int numsSize) {
    long long mx1 = 0, mx2 = 0;

    for (int i = 0; i < numsSize; i++) {
        int x = abs(nums[i]);

        if (x > mx1) {
            mx2 = mx1;
            mx1 = x;
        }
        else if (x > mx2) {
            mx2 = x;
        }
    }

    return (long long)(mx1 * mx2 * 100000);
}
```

**Note:** The C implementation uses `long long` for the result to avoid integer overflow. The multiplication is performed after promoting the operands to `long long`.

## Complexity Analysis

Let `n` be the length of the input array.

| Complexity | Value | Explanation |
|---|---|---|
| Time | O(n) | We traverse the array exactly once. |
| Space | O(1) | We only maintain two variables. |

## Why This Works

At every iteration, `mx1` and `mx2` maintain the two largest absolute values encountered so far.

There are only two possibilities for a new value:

- It is larger than the current maximum, so the old maximum becomes the second maximum.
- It is not larger than the maximum but is larger than the second maximum, so it becomes the new second maximum.

Otherwise, it cannot affect our answer.

Once the traversal is complete, we have the two largest absolute values in the array. Multiplying them by the maximum permitted replacement value gives the maximum possible product.

## Key Takeaway

We do not always need sorting to find the largest elements.

By maintaining the largest and second-largest values during a single traversal, we can solve this problem in O(n) time and O(1) space.

Also, when updating dependent variables, pay attention to assignment order. Sometimes the previous value of a variable is exactly what we need for the next update.