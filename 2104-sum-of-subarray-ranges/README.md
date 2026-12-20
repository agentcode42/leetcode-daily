# [2104. Sum of Subarray Ranges](https://leetcode.com/problems/sum-of-subarray-ranges/)

## Problem

Given an integer array `nums`, the **range** of a subarray is the difference between its maximum and minimum elements.

Return the sum of the ranges of all possible non-empty subarrays of `nums`.

## Approach: Monotonic Stack

A brute-force approach would examine every possible subarray, calculate its minimum and maximum, and add their difference to the result.

Instead, we can calculate the total contribution of every element as a subarray maximum and minimum separately.

The key observation is:

**Sum of Subarray Ranges = Sum of Subarray Maximums - Sum of Subarray Minimums**

### 1. Contribution as a Maximum

For each element `nums[mid]`, find:

- `l`: The index of the previous greater element.
- `r`: The index of the next greater or equal element.

These boundaries determine the subarrays in which `nums[mid]` is the maximum.

The number of possible starting positions is:

`mid - l`

The number of possible ending positions is:

`r - mid`

Therefore, the number of subarrays where this element contributes as the maximum is:

`(mid - l) * (r - mid)`

Its total contribution is:

`nums[mid] * (mid - l) * (r - mid)`

We use a **monotonic decreasing stack** to find these boundaries efficiently.

When the current element is greater than or equal to the element at the top of the stack, we pop the previous element and calculate its contribution.

### 2. Contribution as a Minimum

We repeat the same process to calculate the contribution of every element as a minimum.

This time, we use a **monotonic increasing stack**.

When the current element is smaller than or equal to the element at the top of the stack, we pop the previous element and subtract its contribution.

### 3. Boundary Handling

We iterate from `0` to `n` instead of stopping at `n - 1`.

When `r == n`, we treat it as a virtual boundary. This allows us to pop all remaining elements from the stack and calculate their contributions without requiring an additional cleanup loop.

For duplicate values, using consistent `<=` and `>=` comparisons ensures that equal elements are handled without double-counting.

---

## Python Solution

```python
class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        res = 0
        stack = []

        # Sum of subarray maximums
        for r in range(n + 1):
            while stack and (r == n or nums[stack[-1]] <= nums[r]):
                mid = stack.pop()
                l = -1 if not stack else stack[-1]

                res += nums[mid] * (mid - l) * (r - mid)

            stack.append(r)

        stack = []

        # Sum of subarray minimums
        for r in range(n + 1):
            while stack and (r == n or nums[stack[-1]] >= nums[r]):
                mid = stack.pop()
                l = -1 if not stack else stack[-1]

                res -= nums[mid] * (mid - l) * (r - mid)

            stack.append(r)

        return res
```

## C Solution

```c
long long subArrayRanges(int* nums, int numsSize) {
    int n = numsSize;
    long long res = 0;

    int* stack = calloc(n + 1, sizeof(int));
    int i = -1;

    // Sum of subarray maximums
    for (int r = 0; r <= n; r++) {
        while (i != -1 &&
              ((r == n) || (nums[stack[i]] <= nums[r]))) {

            int mid = stack[i--];
            int l = (i != -1) ? stack[i] : -1;

            res += (long long)nums[mid] * (mid - l) * (r - mid);
        }

        stack[++i] = r;
    }

    i = -1;

    // Sum of subarray minimums
    for (int r = 0; r <= n; r++) {
        while (i != -1 &&
              ((r == n) || (nums[stack[i]] >= nums[r]))) {

            int mid = stack[i--];
            int l = (i != -1) ? stack[i] : -1;

            res -= (long long)nums[mid] * (mid - l) * (r - mid);
        }

        stack[++i] = r;
    }

    free(stack);
    return res;
}
```

**Note:** The cast to `long long` is important in C. Without it, the multiplication could overflow as an integer before being added to the `long long` result.

---

## Complexity Analysis

Let `n` be the length of the input array.

| Operation | Complexity |
|---|---|
| First monotonic stack traversal | O(n) |
| Second monotonic stack traversal | O(n) |
| Total time | **O(n)** |
| Auxiliary space | **O(n)** |

Although the loops contain `while` statements inside `for` loops, each element is pushed onto and popped from the stack at most once per traversal.

Therefore, both traversals take linear time.

## Key Takeaways

- Instead of calculating every subarray's range individually, calculate maximum and minimum contributions independently.
- Monotonic stacks help identify the boundaries where an element remains the maximum or minimum.
- Contribution counting avoids explicitly generating subarrays.
- A virtual boundary at `n` makes it easy to process remaining stack elements.
- Careful handling of equal elements prevents double-counting.
- In C, use `long long` for the contribution multiplication to avoid integer overflow.

**Final Complexity: O(n) time and O(n) auxiliary space.**