# [3500. Minimum Cost to Divide Array Into Subarrays](https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/)

## Problem Overview

We are given two arrays, `nums` and `cost`, along with an integer `k`.

We need to divide `nums` into contiguous, non-empty subarrays while minimizing the total cost.

The cost of a subarray depends on:
- The sum of its elements in `nums`.
- The sum of the corresponding elements in `cost`.
- The number of subarrays already created, represented through the additional `k` contribution.

The objective is to find the minimum possible total cost after dividing the entire array.

## Approach: Prefix Sum + Dynamic Programming

The key observation is that we can use prefix sums to calculate the contribution of any subarray in constant time.

### 1. Prefix Sums

We construct two prefix sum arrays:

- `s[i]`: Sum of the first `i` elements of `nums`.
- `c[i]`: Sum of the first `i` elements of `cost`.

This allows us to calculate:

- Sum of `nums[j...i-1]` using `s[i] - s[j]`.
- Sum of `cost[j...i-1]` using `c[i] - c[j]`.

However, the cost contribution of a new subarray also depends on the remaining elements of the `cost` array.

### 2. Dynamic Programming

Define:

`f[i]` = Minimum cost required to divide the first `i` elements of `nums`.

Initially:

- `f[0] = 0`, because an empty array has no cost.
- All other states are initialized to infinity.

Now, consider the last subarray of the first `i` elements.

Suppose this last subarray starts at index `j` and ends at index `i-1`.

The previous elements, from index `0` to `j-1`, have already been divided optimally, giving us `f[j]`.

The additional cost of choosing this last subarray is:

` s[i] * (c[i] - c[j]) + k * (c[n] - c[j]) `

Therefore, our transition becomes:

`f[i] = min(f[i], f[j] + s[i] * (c[i] - c[j]) + k * (c[n] - c[j]))`

We try every possible starting position `j` for the last subarray and take the minimum.

Finally, `f[n]` gives the minimum cost of dividing the entire array.

## Python Solution

```python
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        s = [0] * (n + 1)
        c = [0] * (n + 1)

        for i in range(n):
            s[i + 1] = s[i] + nums[i]
            c[i + 1] = c[i] + cost[i]

        f = [0] * (n + 1)

        for i in range(1, n + 1):
            f[i] = float('inf')

            for j in range(i):
                f[i] = min(
                    f[i],
                    f[j] + s[i] * (c[i] - c[j]) + k * (c[n] - c[j])
                )

        return f[n]
```

## C Solution

```c
long long minimumCost(int* nums, int numsSize, int* cost, int costSize, int k) {
    int n = numsSize;

    long long* s = calloc(n + 1, sizeof(long long));
    long long* c = calloc(n + 1, sizeof(long long));
    long long* f = calloc(n + 1, sizeof(long long));

    for (int i = 0; i < n; i++) {
        s[i + 1] = s[i] + nums[i];
        c[i + 1] = c[i] + cost[i];
    }

    for (int i = 1; i <= n; i++) {
        f[i] = LLONG_MAX;

        for (int j = 0; j < i; j++) {
            long long val = f[j]
                + s[i] * (c[i] - c[j])
                + 1LL * k * (c[n] - c[j]);

            if (val < f[i]) {
                f[i] = val;
            }
        }
    }

    free(s);
    free(c);
    free(f);

    return f[n];
}
```

## Complexity Analysis

Let `n` be the length of the input arrays.

| Operation | Time Complexity |
|---|---|
| Building prefix sums | O(n) |
| DP transitions | O(n²) |
| Returning the answer | O(1) |

**Overall Time Complexity:** O(n²)

**Space Complexity:** O(n)

We use three arrays of size `n + 1` for prefix sums and DP.

## Notes

- Prefix sums allow us to calculate subarray contributions in O(1) instead of repeatedly iterating over subarrays.
- Dynamic programming considers every possible position where the last subarray can begin.
- The C implementation uses `long long` to avoid integer overflow during cost calculations.
- `1LL * k` ensures multiplication is performed using 64-bit arithmetic.
- Both implementations use the same DP recurrence and have O(n²) time complexity.