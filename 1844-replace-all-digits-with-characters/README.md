# 1844. Replace All Digits with Characters

## Problem Summary

You are given a string `s` containing lowercase English letters and digits.

We need to replace every digit with a character using the following rule:

- For every digit at index `i`, replace it with the character obtained by shifting the previous character forward by the digit's value.
- The previous character is always a lowercase English letter.

For example:

**Input:**
```text
s = "a1c1e1"
```

**Output:**
```text
"abcdef"
```

Explanation:

- `1` after `a` becomes `b`.
- `1` after `c` becomes `d`.
- `1` after `e` becomes `f`.

---

## Intuition

The key observation is that the string follows a fixed pattern:

- Even indices contain letters.
- Odd indices contain digits.

Each digit tells us how many positions to shift the character immediately before it in the alphabet.

We can use ASCII values to perform this operation directly.

In ASCII:
- `ord('a')` gives the integer value of character `a`.
- Adding an integer shifts the character forward.
- `chr()` converts the resulting integer back into a character.

For example:

```python
chr(ord('a') + 1)  # 'b'
chr(ord('c') + 2)  # 'e'
```

There is no need for a separate alphabet lookup or additional data structure.

---

## Approach 1: Python

1. Convert the string into a list so that individual characters can be modified.
2. Iterate through the string starting at index `1`, incrementing by `2`.
3. For each digit:
   - Get the ASCII value of the previous character using `ord()`.
   - Convert the current digit into an integer.
   - Add both values and convert the result back into a character using `chr()`.
4. Join the list back into a string.

### Python Code

```python
class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        arr = list(s)

        for i in range(1, n, 2):
            arr[i] = chr(ord(arr[i-1]) + int(arr[i]))

        return "".join(arr)
```

---

## Approach 2: C

In C, we can simplify the solution further.

Strings in C are character arrays, so we can directly modify the original string without converting it into another data structure.

The important observation is that digit characters are also represented by ASCII values.

For example:

```c
'3' - '0' = 3
```

Therefore, we can convert a digit character into its integer value by subtracting `'0'`.

Then we simply add that value to the previous character.

### C Code

```c
char* replaceDigits(char* s) {
    int n = strlen(s);

    for (int i = 1; i < n; i += 2) {
        s[i] = s[i-1] + (s[i] - '0');
    }

    return s;
}
```

---

## Complexity Analysis

Let `n` be the length of the input string.

| Complexity | Python | C |
|---|---|---|
| Time | O(n) | O(n) |
| Auxiliary Space | O(n) | O(1) |

**Time Complexity: O(n)**

We iterate through approximately half of the string, processing every digit. Therefore, the overall time complexity is O(n).

**Space Complexity:**

- **Python:** O(n), because we convert the string into a list and construct the resulting string.
- **C:** O(1), because we modify the original character array directly without allocating additional memory.

---

## Key Takeaway

This problem is a simple application of ASCII arithmetic.

Instead of using a separate alphabet or mapping characters manually, we can use the numeric representation of characters to shift them directly.

The C implementation is particularly space-efficient because it modifies the input string in place.