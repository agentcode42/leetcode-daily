# LeetCode 3738 — Longest Non-Decreasing Subarray After Replacing at Most One Element

# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element

[LeetCode Problem](https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/)

## Problem Summary

Given an integer array `nums`, we can replace **at most one element** with any integer.

Our task is to find the maximum length of a contiguous non-decreasing subarray that can be obtained.

A subarray is non-decreasing if:

`nums[i] <= nums[i + 1]`

The replacement can be used to:
- Extend an existing non-decreasing subarray.
- Connect two non-decreasing subarrays by replacing the element between them.

## Approach: Prefix and Suffix Arrays

Instead of trying every possible replacement value, we can determine how long the non-decreasing subarrays extend on both sides of every index.

We build two arrays:

### 1. Prefix Array

`prefix[i]` stores the length of the longest non-decreasing subarray ending at index `i`.

We traverse from left to right.

- If `nums[i] >= nums[i-1]`, we extend the previous subarray.
- Otherwise, we start a new subarray with length 1.

```python
prefix = [1] * n

for i in range(1, n):
    if nums[i] >= nums[i-1]:
        prefix[i] = prefix[i-1] + 1
```

### 2. Suffix Array

`suffix[i]` stores the length of the longest non-decreasing subarray starting at index `i`.

We traverse from right to left.

- If `nums[i] <= nums[i+1]`, we extend the subarray to the right.
- Otherwise, we start a new subarray with length 1.

```python
suffix = [1] * n

for i in range(n-2, -1, -1):
    if nums[i] <= nums[i+1]:
        suffix[i] = suffix[i+1] + 1
```

## Combining the Two Sides

Now consider replacing the element at index `i`.

There are three possibilities.

### Case 1: Connect Both Sides

We can connect the left and right non-decreasing subarrays if:

`nums[i-1] <= nums[i+1]`

This condition guarantees that we can choose a replacement value between the two neighboring elements.

The resulting length is:

`prefix[i-1] + 1 + suffix[i+1]`

The additional 1 represents the replaced element.

### Case 2: Cannot Connect Both Sides

If:

`nums[i-1] > nums[i+1]`

We cannot connect both subarrays with a single replacement.

However, we can still extend either side independently.

Extend the left:

`prefix[i-1] + 1`

Extend the right:

`suffix[i+1] + 1`

We take the maximum of these possibilities.

### Case 3: Replace an Endpoint

When replacing the first element, we can extend the suffix:

`suffix[1] + 1`

When replacing the last element, we can extend the prefix:

`prefix[n-2] + 1`

We also initialize the answer using the longest existing non-decreasing subarray, since replacement is optional.

## Python Solution

```python
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1

        prefix = [1] * n
        suffix = [1] * n
        res = 1

        for i in range(1, n):
            if nums[i] >= nums[i-1]:
                prefix[i] = prefix[i-1] + 1
            res = max(prefix[i], res)

        for i in range(n-2, -1, -1):
            if nums[i] <= nums[i+1]:
                suffix[i] = suffix[i+1] + 1

        res = max(res, suffix[1] + 1)
        res = max(res, prefix[-2] + 1)

        for i in range(1, n-1):
            if nums[i-1] <= nums[i+1]:
                res = max(
                    res,
                    prefix[i-1] + suffix[i+1] + 1
                )
            else:
                res = max(
                    res,
                    prefix[i-1] + 1,
                    suffix[i+1] + 1
                )

        return res
```

## C Solution

```c
int longestSubarray(int* nums, int numsSize) {
    int n = numsSize;
    if (n == 1) return 1;

    int* prefix = malloc(n * sizeof(int));
    int* suffix = malloc(n * sizeof(int));

    for (int i = 0; i < n; i++) {
        prefix[i] = 1;
        suffix[i] = 1;
    }

    int res = 1;

    for (int i = 1; i < n; i++) {
        if (nums[i] >= nums[i-1]) {
            prefix[i] = prefix[i-1] + 1;
        }
        res = (res < prefix[i]) ? prefix[i] : res;
    }

    for (int i = n-2; i >= 0; i--) {
        if (nums[i] <= nums[i+1]) {
            suffix[i] = suffix[i+1] + 1;
        }
    }

    res = (suffix[1] + 1 > res) ? suffix[1] + 1 : res;
    res = (prefix[n-2] + 1 > res) ? prefix[n-2] + 1 : res;

    for (int i = 1; i < n-1; i++) {
        if (nums[i-1] <= nums[i+1]) {
            int curr = prefix[i-1] + suffix[i+1] + 1;
            res = (res < curr) ? curr : res;
        }
        else {
            res = (res < prefix[i-1] + 1)
                ? prefix[i-1] + 1 : res;

            res = (res < suffix[i+1] + 1)
                ? suffix[i+1] + 1 : res;
        }
    }

    free(prefix);
    free(suffix);

    return res;
}
```

## Complexity Analysis

Let `n` be the length of the input array.

| Operation | Time Complexity |
|---|---|
| Build prefix array | O(n) |
| Build suffix array | O(n) |
| Evaluate replacements | O(n) |

**Total Time Complexity:** O(n)

**Space Complexity:** O(n)

We use two auxiliary arrays, each of size `n`.

## Key Takeaway

The important insight is that replacing an element can potentially connect two non-decreasing subarrays.

Prefix and suffix arrays let us calculate the maximum possible length around every replacement position in constant time.

The crucial condition for merging both sides is:

`nums[i-1] <= nums[i+1]`

This turns what could have been repeated subarray scanning into a linear-time solution.