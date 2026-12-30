# [2053. Kth Distinct String in an Array](https://leetcode.com/problems/kth-distinct-string-in-an-array/)

## Problem Overview

Given an array of strings `arr` and an integer `k`, find the **kth distinct string** in the array.

A string is considered distinct if it appears exactly once.

The order matters. We must find the kth distinct string based on its original position in the array, not alphabetical order.

If there are fewer than `k` distinct strings, return an empty string `""`.

## Example

**Input:**
```python
arr = ["d", "b", "c", "b", "c", "a"]
k = 2
```

**Output:**
```python
"a"
```

**Explanation:**

First, identify strings that appear exactly once:

| String | Frequency | Distinct? |
|---|---:|---|
| d | 1 | Yes |
| b | 2 | No |
| c | 2 | No |
| b | 2 | No |
| c | 2 | No |
| a | 1 | Yes |

The distinct strings in their original order are:

`["d", "a"]`

The second distinct string is `"a"`.

---

## Approach: Frequency Counting + Array Traversal

The problem has two requirements:

1. We need to know how many times each string appears.
2. We need to preserve the original array order when finding the kth distinct string.

We can solve this using a frequency counter and then traverse the original array.

### Step 1: Count string frequencies

In Python, we can use `Counter`:

```python
count = Counter(arr)
```

This gives us the frequency of every string.

For example:

```python
arr = ["d", "b", "c", "b", "c", "a"]

count = {
    "d": 1,
    "b": 2,
    "c": 2,
    "a": 1
}
```

Now we know which strings appear exactly once.

### Step 2: Traverse the original array

We iterate through the original array rather than the frequency dictionary.

Why?

Because the question asks for the kth distinct string in the original array order.

Whenever we find a string whose frequency is exactly one, we decrement `k`.

```python
for a in arr:
    if count[a] == 1:
        k -= 1

    if k == 0:
        return a
```

When `k` reaches zero, we have found the required string.

If we finish the traversal without finding it, return an empty string.

## Python Solution

```python
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = Counter(arr)

        for a in arr:
            if count[a] == 1:
                k -= 1

            if k == 0:
                return a

        return ""
```

---

## C Solution: Nested Loops and strcmp()

In C, we can implement the same logic without using a hash map or any complex data structure.

Instead, we use two nested loops to count the occurrences of each string.

### Step 1: Count occurrences manually

For every string at index `i`, traverse the entire array using another loop.

```c
int count = 0;

for (int j = 0; j < arrSize; j++) {
    if (strcmp(arr[i], arr[j]) == 0)
        count++;
}
```

`strcmp()` compares the contents of two strings.

It returns `0` when both strings are equal.

We need `strcmp()` because comparing two string pointers directly with `==` would compare their memory addresses, not their contents.

### Step 2: Find the kth distinct string

Once we have the frequency:

- If `count == 1`, the string appears exactly once.
- Decrement `k`.
- When `k == 0`, return the current string.

### Complete C Solution

```c
#include <string.h>

char* kthDistinct(char** arr, int arrSize, int k) {
    for (int i = 0; i < arrSize; i++) {
        int count = 0;

        for (int j = 0; j < arrSize; j++) {
            if (strcmp(arr[i], arr[j]) == 0)
                count++;
        }

        if (count == 1) {
            k--;

            if (k == 0)
                return arr[i];
        }
    }

    return "";
}
```

---

## Complexity Analysis

Let:

- `n` = number of strings in the array.
- `L` = maximum length of a string.

### Python Solution

| Operation | Complexity |
|---|---|
| Build Counter | O(n) average |
| Traverse array | O(n) |
| Total time | O(n) average |
| Extra space | O(n) |

### C Solution

The outer loop runs `n` times.

For every iteration, the inner loop also runs `n` times.

Each `strcmp()` comparison can take up to O(L).

| Operation | Complexity |
|---|---|
| Outer loop | O(n) |
| Inner loop | O(n) |
| String comparison | O(L) |
| Total time | O(n² × L) |
| Extra space | O(1) |

The C solution uses constant auxiliary space because it only maintains a counter and loop variables. It does not create another array or allocate additional memory.

---

## Python vs C

| Feature | Python | C |
|---|---|---|
| Frequency counting | Counter | Nested loops |
| String comparison | `==` | `strcmp()` |
| Extra data structure | Dictionary | None |
| Time complexity | O(n) average | O(n² × L) |
| Extra space | O(n) | O(1) |

## Key Takeaways

1. Frequency counting helps identify elements that appear exactly once.
2. Traversing the original array preserves the required order.
3. In Python, `Counter` makes frequency counting straightforward.
4. In C, nested loops can replace a hash map when we want a simple array-based implementation.
5. C strings are character arrays accessed through pointers, so use `strcmp()` to compare their contents.

**Main observation:** We don't need to sort the array or create a separate list of distinct strings. We only need to identify strings with frequency one and count them in their original order.