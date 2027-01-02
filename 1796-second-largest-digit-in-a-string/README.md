# [1796. Second Largest Digit in a String](https://leetcode.com/problems/second-largest-digit-in-a-string/)

## Problem Overview

Given a string `s` containing lowercase English letters and digits, find the **second largest unique digit** present in the string.

- If the second largest unique digit exists, return it.
- Otherwise, return `-1`.

### Example 1

**Input:**
```python
s = "dfa12321afd"
```

**Output:**
```python
2
```

**Explanation:**

The unique digits are `1`, `2`, and `3`.

The largest digit is `3`, and the second largest is `2`.

### Example 2

**Input:**
```python
s = "abc1111"
```

**Output:**
```python
-1
```

**Explanation:**

Only one unique digit (`1`) is present, so there is no second largest digit.

---

## Approach 1: Track the Two Largest Unique Digits

### Intuition

We only need the two largest **distinct** digits.

Instead of sorting all the digits or storing every digit, we can maintain two variables:

- `first`: Largest digit found so far.
- `second`: Second largest unique digit found so far.

Initially, both are `-1` because digits range from `0` to `9`.

### Logic

Traverse the string character by character.

1. Check whether the current character is a digit using `isdigit()`.
2. Convert the character into an integer.
3. Compare it with the two largest digits:

   - If `n > first`, the current digit becomes the new largest. The previous largest becomes the second largest.
   - Otherwise, if `second < n < first`, update the second largest.
   - Ignore duplicate digits because they cannot become the second largest unique digit.

4. Return `second` after processing the entire string.

### Python Code

```python
class Solution:
    def secondHighest(self, s: str) -> int:
        first, second = -1, -1

        for c in s:
            if c.isdigit():
                n = int(c)

                if n > first:
                    second = first
                    first = n

                elif second < n < first:
                    second = n

        return second
```

### Walkthrough

Consider:

```python
s = "dfa12321afd"
```

Initially:

```python
first = -1
second = -1
```

| Character | Digit | first | second | Explanation |
|---|---:|---:|---:|---|
| d | - | -1 | -1 | Not a digit |
| f | - | -1 | -1 | Not a digit |
| a | - | -1 | -1 | Not a digit |
| 1 | 1 | 1 | -1 | New largest |
| 2 | 2 | 2 | 1 | New largest, previous largest becomes second |
| 3 | 3 | 3 | 2 | New largest, previous largest becomes second |
| 2 | 2 | 3 | 2 | Already the second largest |
| 1 | 1 | 3 | 2 | Smaller than second |
| a | - | 3 | 2 | Not a digit |
| f | - | 3 | 2 | Not a digit |
| d | - | 3 | 2 | Not a digit |

Final result:

```python
return 2
```

### Complexity Analysis

Let `n` be the length of the string.

- **Time Complexity: O(n)** — We traverse the string once, performing constant-time operations for each character.
- **Space Complexity: O(1)** — Only two variables are maintained, regardless of input size.

---

## Approach 2: Digit Presence Array

### Intuition

There are only 10 possible digits, from `0` to `9`.

We can use an array of size 10 to record which digits appear in the string.

Initially, every position contains `-1`, meaning that the corresponding digit has not appeared.

When we encounter a digit `n`, mark:

```python
nums[n] = n
```

After processing the string, traverse the array in reverse order to find the largest and second largest unique digits.

### Python Code

```python
class Solution:
    def secondHighest(self, s: str) -> int:
        nums = [-1] * 10

        for c in s:
            if c.isdigit():
                n = int(c)
                nums[n] = n

        count = 0

        for i in reversed(nums):
            if i > -1:
                count += 1

                if count > 1:
                    return i

        return -1
```

### Walkthrough

For:

```python
s = "dfa12321afd"
```

After processing the string:

```python
nums = [-1, 1, 2, 3, -1, -1, -1, -1, -1, -1]
```

The array records the presence of each digit.

Now traverse it in reverse:

| Digit | Present? | Count |
|---|---|---:|
| 9 | No | 0 |
| 8 | No | 0 |
| 7 | No | 0 |
| 6 | No | 0 |
| 5 | No | 0 |
| 4 | No | 0 |
| 3 | Yes | 1 |
| 2 | Yes | 2 |

The second unique digit encountered is `2`.

Return:

```python
2
```

### Complexity Analysis

Let `n` be the length of the string.

- **Time Complexity: O(n + 10) = O(n)** — One traversal processes the string, and another traverses the fixed-size array of 10 elements.
- **Space Complexity: O(10) = O(1)** — The array always contains exactly 10 elements.

---

## Approach 3: C Implementation

The same two-variable approach can be implemented in C.

### Key Differences from Python

1. Python provides `isdigit()` directly. In C, we use `isdigit()` from `ctype.h`.
2. A character digit must be converted into an integer using:

   ```c
   int n = s[i] - '0';
   ```

   This works because digit characters have consecutive character codes.

3. We traverse the string until we reach the null terminator `'\0'`.

### C Code

```c
#include <ctype.h>

int secondHighest(char* s) {
    int first = -1, second = -1;

    for (int i = 0; s[i] != '\0'; i++) {
        if (isdigit(s[i])) {
            int n = s[i] - '0';

            if (n > first) {
                second = first;
                first = n;
            }
            else if (second < n && n < first) {
                second = n;
            }
        }
    }

    return second;
}
```

### Complexity Analysis

Let `n` be the length of the string.

- **Time Complexity: O(n)** — Every character is visited exactly once.
- **Space Complexity: O(1)** — Only two variables and a few temporary values are used.

---

## Final Comparison

| Approach | Time Complexity | Space Complexity |
|---|---|---|
| Two largest variables | O(n) | O(1) |
| Digit presence array | O(n) | O(1) |
| C two-variable implementation | O(n) | O(1) |

## Key Takeaway

The important observation is that we need the two largest **unique** digits, not the two largest occurrences.

By maintaining `first` and `second`, we can solve the problem in a single traversal without sorting or storing all the digits.

The presence-array approach takes advantage of the limited digit range, while the two-variable approach is more compact and requires no additional array.