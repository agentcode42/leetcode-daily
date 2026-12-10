# 2295. Replace Elements in an Array

[LeetCode Problem Link](https://leetcode.com/problems/replace-elements-in-an-array/)

## Problem Summary

You are given an integer array `nums` and a list of replacement operations.

Each operation is represented as `[x, y]`, meaning:

- Find the element `x` in `nums`.
- Replace `x` with `y`.

All operations must be performed in the given order.

Return the modified array after processing every operation.

### Example

**Input:**
```python
nums = [1, 2, 4, 6]
operations = [[1, 3], [4, 7], [6, 1]]
```

**Output:**
```python
[3, 2, 7, 1]
```

## Approach: HashMap (Value → Index)

The key observation is that we don't actually need to search the array every time we perform a replacement.

Instead, we can maintain a mapping between each element's value and its current index.

For example:

```python
nums = [1, 2, 4, 6]

index = {
    1: 0,
    2: 1,
    4: 2,
    6: 3
}
```

Now, whenever we need to replace a value, we can directly find its position using the mapping.

This allows every replacement operation to be performed in constant average time.

## Python Solution

```python
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        index = {x: i for i, x in enumerate(nums)}

        for x0, x1 in operations:
            i = index[x0]
            nums[i] = x1
            index[x1] = i

        return nums
```

### Step-by-Step Explanation

**1. Build the index mapping**

```python
index = {x: i for i, x in enumerate(nums)}
```

Store every number as a key and its current position as the value.

**2. Process each operation**

```python
for x0, x1 in operations:
```

For every operation, we need to replace `x0` with `x1`.

**3. Find the current position**

```python
i = index[x0]
```

Instead of searching through `nums`, we directly retrieve the position of `x0` from our dictionary.

**4. Update the array**

```python
nums[i] = x1
```

Replace the old value with the new value.

**5. Update the mapping**

```python
index[x1] = i
```

The new value now occupies the same position, so we update its mapping.

We don't need to delete `index[x0]` in Python because the problem guarantees that every operation uses a value that currently exists in the array, and replacement values are not already present.

**6. Return the modified array**

```python
return nums
```

### Python Example Walkthrough

Initial array:

```python
nums = [1, 2, 4, 6]
```

Initial mapping:

```python
{1: 0, 2: 1, 4: 2, 6: 3}
```

| Operation | Array after replacement |
|---|---|
| `[1, 3]` | `[3, 2, 4, 6]` |
| `[4, 7]` | `[3, 2, 7, 6]` |
| `[6, 1]` | `[3, 2, 7, 1]` |

Notice that after replacing `1` with `3`, we store `3` at the same index.

This is important because subsequent operations must always use the current positions of the values.

---

## C Solution

In C, we can use an array as a direct-address lookup table instead of a HashMap.

Since the problem guarantees that the values are within the range `1` to `1,000,000`, we can allocate an index array of size `1,000,001`.

The array stores:

- `index[x] = i`: value `x` is currently at position `i`.
- `index[x] = -1`: value `x` is no longer present.

```c
/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* arrayChange(int* nums, int numsSize, int** operations,
                 int operationsSize, int* operationsColSize,
                 int* returnSize) {

    int index[1000001] = {-1};

    for (int i = 0; i < numsSize; i++)
        index[nums[i]] = i;

    for (int i = 0; i < operationsSize; i++) {
        int x = operations[i][0];
        int y = operations[i][1];

        int idx = index[x];

        nums[idx] = y;

        index[x] = -1;
        index[y] = idx;
    }

    *returnSize = numsSize;
    return nums;
}
```

### Step-by-Step Explanation

**1. Initialize the lookup array**

```c
int index[1000001] = {-1};
```

This initializes the first element to `-1` and all remaining elements to `0` in C.

However, this is an important detail: it does NOT initialize the entire array to `-1`.

For this solution, we only access `index[x]` for values that currently exist, and every such value has its position assigned during initialization or a previous replacement. Therefore, the other initial values are never used.

**2. Store the initial positions**

```c
for (int i = 0; i < numsSize; i++)
    index[nums[i]] = i;
```

Build the direct mapping from each value to its position.

**3. Read the replacement operation**

```c
int x = operations[i][0];
int y = operations[i][1];
```

Here, `x` is the old value and `y` is the new value.

**4. Find the current index**

```c
int idx = index[x];
```

Directly retrieve the position of the old value.

**5. Update the array**

```c
nums[idx] = y;
```

Replace the old value with the new one.

**6. Update both mappings**

```c
index[x] = -1;
index[y] = idx;
```

Mark the old value as absent and store the position of the new value.

Unlike the Python version, explicitly invalidating the old mapping in C is useful for maintaining a clear representation of the current array.

**7. Set the return size**

```c
*returnSize = numsSize;
return nums;
```

The array length does not change, so we return the modified original array.

---

## Complexity Analysis

Let:

- `N` = number of elements in `nums`.
- `M` = number of replacement operations.
- `V` = maximum possible value (`1,000,000`).

| Operation | Time Complexity |
|---|---|
| Build initial mapping | O(N) |
| Process each replacement | O(1) average |
| Process all operations | O(M) |
| Return the array | O(1) |

**Python:**

- Time Complexity: **O(N + M)** average.
- Auxiliary Space: **O(N)** for the dictionary.

**C:**

- Time Complexity: **O(N + M)**.
- Auxiliary Space: **O(V)** for the direct-address lookup array.

The C solution uses a fixed-size lookup array based on the problem's value constraints, while Python uses a dictionary that stores only the values currently present.

## Key Takeaway

The important optimization is to avoid repeatedly searching for an element in the array.

By maintaining a `value → index` mapping, we can locate every element in constant time and update its position mapping immediately after replacement.

This turns a potentially O(N × M) repeated-search solution into an efficient **O(N + M)** solution.

**Core technique:** HashMap / Direct Addressing + Array Index Tracking.