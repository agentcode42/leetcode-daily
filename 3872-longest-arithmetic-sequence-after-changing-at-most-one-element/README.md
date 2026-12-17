# [3872. Longest Arithmetic Sequence After Changing at Most One Element](https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/)

## Problem Overview

Given an integer array `nums`, we can change **at most one element** to any integer value.

The goal is to find the length of the longest contiguous arithmetic subarray that can be obtained after making this change.

An arithmetic subarray is a contiguous subarray where the difference between every pair of consecutive elements is the same.

## Approach: Prefix and Suffix DP

Instead of trying every possible replacement value, we use two DP arrays to store information about arithmetic sequences ending at or starting from each index.

### 1. Prefix DP

`prefix[i]` stores two values:

- `prefix[i][0]`: Length of the longest arithmetic subarray ending at index `i`.
- `prefix[i][1]`: Common difference of that arithmetic subarray.

We compare the current difference with the previous prefix difference:

```python
diff = nums[i] - nums[i-1]

if prefix[i-1][1] == diff:
    prefix[i][0] = prefix[i-1][0] + 1
    prefix[i][1] = diff
else:
    prefix[i] = [2, diff]
```

If the difference remains the same, we extend the existing sequence. Otherwise, we start a new arithmetic sequence of length 2.

We also maintain `res`, the longest arithmetic subarray found without making any changes.

If `res == n`, the entire array is already arithmetic, so we can return immediately.

Otherwise, we increment `res` by one because changing one element can always preserve or improve the answer by at least one for the non-arithmetic case.

### 2. Suffix DP

Similarly, `suffix[i]` stores:

- `suffix[i][0]`: Length of the longest arithmetic subarray starting at index `i`.
- `suffix[i][1]`: Common difference of that subarray.

We calculate it from right to left.

```python
diff = nums[i+1] - nums[i]

if suffix[i+1][1] == diff:
    suffix[i][0] = suffix[i+1][0] + 1
    suffix[i][1] = diff
else:
    suffix[i] = [2, diff]
```

This gives us the arithmetic sequence information on the right side of every index.

### 3. Try Changing Each Middle Element

Now we consider changing each element at index `i`, where `1 <= i < n-1`.

The idea is to connect the arithmetic sequences on both sides by replacing `nums[i]` with a suitable value.

For the three elements:

```text
nums[i-1],  ?,  nums[i+1]
```

To make them arithmetic, the middle element must be:

```text
(nums[i-1] + nums[i+1]) / 2
```

Therefore, the difference between the two neighboring elements must be even.

```python
d = nums[i+1] - nums[i-1]

if d % 2 != 0:
    continue

diff = d // 2
```

Once we know the required common difference, we check three possibilities.

**Case 1: Extend the left sequence**

If the prefix sequence ending at `i-1` already has the required difference, we can extend it by adding the modified middle element and the right neighbor.

```python
if prefix[i-1][1] == diff:
    res = max(res, prefix[i-1][0] + 2)
```

**Case 2: Extend the right sequence**

If the suffix sequence starting at `i+1` has the required difference, we can extend it using the modified middle element and the left neighbor.

```python
if suffix[i+1][1] == diff:
    res = max(res, suffix[i+1][0] + 2)
```

**Case 3: Connect both sequences**

If both prefix and suffix sequences have the same required difference, we can connect them through the modified element.

```python
if prefix[i-1][1] == suffix[i+1][1] == diff:
    res = max(
        res,
        prefix[i-1][0] + suffix[i+1][0] + 1
    )
```

We add one because the modified middle element connects the two sequences.

Finally, return `res`.

## Complexity Analysis

Let `n` be the length of the input array.

| Operation | Time Complexity |
|---|---|
| Build prefix DP | O(n) |
| Build suffix DP | O(n) |
| Check possible replacements | O(n) |

- **Time Complexity:** O(n) — We make three linear passes through the array.
- **Space Complexity:** O(n) — We maintain two DP arrays, each storing the length and common difference.

## Notes

- Prefix and suffix DP allow us to understand the longest arithmetic sequences on both sides of every index.
- We don't need to actually modify the array. We only calculate the value that would be required to connect the sequences.
- The even-difference check ensures that the replacement value is an integer.
- Checking the left, right, and combined possibilities ensures that we consider all ways the modified element can extend an arithmetic subarray.
- Both Python and C implementations use the same underlying logic. The C implementation allocates the prefix and suffix arrays dynamically using `malloc`.