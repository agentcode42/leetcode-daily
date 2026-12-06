# 3561. Resulting String After Adjacent Removals

[LeetCode Problem](https://leetcode.com/problems/resulting-string-after-adjacent-removals/)

## Problem Summary

Given a string `s` containing lowercase English letters, repeatedly remove the **leftmost pair of adjacent characters** that are consecutive in the alphabet. The pair can appear in either order:

- `a` and `b`
- `b` and `a`

The alphabet is circular, so `a` and `z` are also considered consecutive.

Return the string after no more removable adjacent pairs remain.

## Approach: Stack

A direct simulation could repeatedly search the string for a removable pair, delete it, and shift the remaining characters. However, deleting from the middle of a string requires moving characters, and repeatedly scanning the string can be expensive.

Instead, process the input from left to right using a stack.

For each character `c`:

1. If the stack is not empty, compare `c` with the character at the top of the stack.
2. If they are consecutive in the circular alphabet, remove the stack's top character. The current character is also removed, so do not push it.
3. Otherwise, push `c` onto the stack.
4. After processing every character, the stack contains the resulting string.

The important observation is that the stack already contains a reduced prefix: there are no removable adjacent pairs inside it. When a new character arrives, the only new pair that can be formed is between that character and the current stack top. Therefore, we only need to check the top of the stack.

## Checking Consecutive Characters

Convert both characters to their character codes and take the absolute difference:

```python
abs(ord(previous) - ord(current))
```

For lowercase English letters, the difference is:

- `1` for ordinary consecutive letters, such as `a` and `b` or `d` and `c`.
- `25` for the circular pair `a` and `z`.

So the pair is removable when:

```python
abs(ord(previous) - ord(current)) in (1, 25)
```

This handles both possible character orders without separate conditions.

## Walkthrough

Consider `s = "adcb"`.

| Character | Action | Stack |
|---|---|---|
| `a` | Stack is empty, so push `a` | `a` |
| `d` | `a` and `d` are not consecutive, so push `d` | `ad` |
| `c` | `d` and `c` differ by `1`, so remove both | `a` |
| `b` | `a` and `b` differ by `1`, so remove both | empty |

The final result is an empty string: `""`.

The last removal becomes possible because the earlier `d` and `c` were removed. The stack naturally handles this kind of chain reaction as it processes the next character.

### Circular Alphabet Example

For `s = "zadb"`:

- `z` is pushed.
- `a` removes `z`, because `abs(ord('z') - ord('a')) == 25`.
- `d` and `b` remain because they are not consecutive.

The result is `"db"`.

## Python Solution

```python
class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for c in s:
            if stack and abs(ord(stack[-1]) - ord(c)) in (1, 25):
                stack.pop()
            else:
                stack.append(c)

        return "".join(stack)
```

## C Solution

```c
#include <stdlib.h>
#include <string.h>

char* resultingString(char* s) {
    int n = strlen(s);
    char* stack = (char*)malloc((n + 1) * sizeof(char));
    int top = 0;

    for (int i = 0; i < n; i++) {
        char c = s[i];

        if (top > 0) {
            int d = abs(stack[top - 1] - c);

            if (d == 1 || d == 25) {
                top--;
                continue;
            }
        }

        stack[top++] = c;
    }

    stack[top] = '\0';
    return stack;
}
```

### C Implementation Notes

- `top` represents the number of characters currently stored in the stack. The stack's top element is at `stack[top - 1]`.
- When a pair is found, `top--` removes the previous character logically. The current character is skipped with `continue`.
- The allocated buffer has `n + 1` positions: at most `n` characters can remain, plus one position for the terminating `\0`.
- `stdlib.h` provides `malloc` and `abs`; `string.h` provides `strlen`.
- The returned string is dynamically allocated. In ordinary C code, the caller is responsible for freeing it when it is no longer needed.

## Why the Stack Works

After processing any prefix of the input, the stack represents that prefix after all removable pairs have been handled, and it contains no removable adjacent pair.

When the next character is read, it is added at the end of the processed prefix. Since the existing stack has no removable pair, the only possible new removable pair is formed by the new character and the stack's last character.

- If they are consecutive, both are removed. The remaining stack was already reduced, so it remains valid.
- If they are not consecutive, pushing the new character leaves no removable pair at the new boundary.

Therefore, after every character is processed, the stack remains the reduced form of the scanned prefix. Once the scan finishes, the stack is the required resulting string.

## Complexity Analysis

Let `n` be the length of the input string.

- **Time Complexity: `O(n)`** — Each character is processed once. Every character is pushed at most once and popped at most once, so all stack operations take `O(n)` time in total.
- **Space Complexity: `O(n)`** — In the worst case, no characters are removed and the stack stores the entire input.

## Key Takeaway

When removing adjacent pairs can create new adjacencies, a stack is often a natural choice. It keeps the already-processed portion reduced and lets each new character be checked against only the most recent surviving character.
