# 2256. Minimum Average Difference

[LeetCode Problem – Minimum Average Difference](https://leetcode.com/problems/minimum-average-difference/)

## Problem Summary

Given an integer array `nums`, we need to find an index `i` where the absolute difference between the average of the elements on the left and the average of the elements on the right is minimum.

For every index `i`:

- **Left Average:** Average of elements from index `0` to `i`.
- **Right Average:** Average of elements from index `i + 1` to `n - 1`.

Important conditions:
- Both averages use integer division (floor division).
- If there are no elements on the right, the right average is considered `0`.
- If multiple indices have the same minimum difference, return the smallest index.

## Intuition

A straightforward approach would calculate the left and right sums separately for every index.

However, repeatedly calculating these sums would be inefficient.

Instead, we can use two observations:

1. The total sum of the entire array can be calculated once.
2. While traversing the array, we can maintain a running prefix sum.

This allows us to calculate both averages in constant time at every index.

## Approach: Prefix Sum + Total Sum

### Step 1: Calculate the Total Sum

First, calculate the sum of all elements in the array.

```python
total = sum(nums)
```

This gives us the sum of the entire array without needing to traverse the right portion separately.

### Step 2: Maintain a Running Left Sum

Initialize `left = 0`.

As we iterate through the array, add the current element to `left`.

```python
left += x
```

Now:
- `left` represents the sum from index `0` to `i`.
- `total - left` represents the sum of all elements after index `i`.

### Step 3: Calculate Both Averages

The left portion always contains at least one element because we include the current index.

Therefore:

```python
left_avg = left // (i + 1)
```

For the right portion, the number of elements is:

```python
n - 1 - i
```

If elements remain on the right:

```python
right_avg = (total - left) // (n - i - 1)
```

If we are at the last index, there are no elements on the right, so its average is `0`.

### Step 4: Calculate the Difference

Calculate the absolute difference between the two averages:

```python
avg = abs(left_avg - right_avg)
```

If this difference is smaller than our previously recorded minimum, update the minimum and store the current index.

Using a strict `<` comparison is important because it preserves the first index when multiple indices have the same minimum difference.

---

## Python Solution

```python
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)

        left, min_avg, res = 0, float('inf'), 0

        for i, x in enumerate(nums):
            left += x

            avg = abs(
                left // (i + 1) -
                (total - left) // (max(n - 1 - i, 1))
            )

            if avg < min_avg:
                min_avg = avg
                res = i

        return res
```

### Python Implementation Detail

There is one small optimization in the Python implementation:

```python
max(n - 1 - i, 1)
```

This prevents division by zero at the last index.

At the last index, `total - left` is already zero, so dividing it by `1` produces `0`, which is exactly the required right average.

This lets us calculate the average using one expression without writing a separate conditional statement.

---

## C Solution

```c
int minimumAverageDifference(int* nums, int numsSize) {
    long long total = 0;
    long long left = 0;
    long long min_avg = 0;
    int res = 0;

    for (int i = 0; i < numsSize; i++)
        total += nums[i];

    min_avg = total;

    for (int i = 0; i < numsSize; i++) {
        left += nums[i];

        int leftAvg = left / (i + 1);

        int rightAvg = (i == numsSize - 1)
            ? 0
            : (total - left) / (numsSize - i - 1);

        int diff = abs(leftAvg - rightAvg);

        if (diff < min_avg) {
            min_avg = diff;
            res = i;
        }
    }

    return res;
}
```

### C Implementation Details

**1. Why use `long long`?**

The sum of all array elements can exceed the range of a regular 32-bit signed integer.

Using `long long` for `total` and `left` prevents integer overflow during sum calculations.

**2. Why initialize `min_avg = total`?**

The minimum difference cannot exceed the total sum because the averages are non-negative and bounded by the maximum array element, but initializing with `total` is a convenient starting value here.

The first index is always processed, and its difference will be no greater than `total` under the problem constraints.

**3. Handling the last index**

Unlike Python, the C implementation explicitly checks whether we are at the last index:

```c
int rightAvg = (i == numsSize - 1)
    ? 0
    : (total - left) / (numsSize - i - 1);
```

This avoids division by zero and correctly handles the empty right portion.

---

## Complexity Analysis

Let `n` be the length of the input array.

| Operation | Time Complexity |
|---|---|
| Calculate total sum | O(n) |
| Traverse the array | O(n) |
| Calculate averages and differences | O(1) per index |

**Overall Time Complexity: O(n)**

We traverse the array twice: once to calculate the total sum and once to evaluate every index.

**Space Complexity: O(1)**

We only maintain a few variables. No additional array or data structure is required.

---

## Key Takeaway

The main optimization is recognizing that we don't need to calculate the left and right sums independently for every index.

By calculating the total sum once and maintaining a running prefix sum, we can obtain:

- Left sum directly from the running sum.
- Right sum by subtracting the left sum from the total.

This reduces the solution to a single preprocessing pass and one traversal, achieving **O(n) time and O(1) extra space**.

A simple example of how prefix sums and total sums can eliminate repeated calculations.