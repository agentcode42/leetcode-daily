# [1961. Check If String Is a Prefix of Array](https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/)

## Problem

Given a string `s` and an array of strings `words`, determine whether `s` is equal to the concatenation of some prefix of the array `words`.

A prefix means taking consecutive words starting from the first element. We cannot skip words or change their order.

Return `True` if such a prefix exists; otherwise, return `False`.

## Approach: Character-by-Character Comparison

Instead of concatenating the words into a new string, we can directly compare their characters with the characters in `s`.

1. Get the length of `s` and initialize a pointer `i = 0` to track the current position in `s`.
2. Iterate through each word in `words`, starting from the first word.
3. For every character in the current word:
   - Check whether `i` is still within the bounds of `s`.
   - Compare the current character of the word with `s[i]`.
   - If they match, increment `i`.
   - If they don't match, return `False` immediately.
4. After finishing each word, check whether `i` has reached the length of `s`.
   - If it has, return `True`, since the concatenation of the words processed so far exactly matches `s`.
5. If all words are processed and `s` is not completely matched, return `False`.

The important detail is checking for the end of `s` after completing each word, not after every character. This ensures that `s` matches the concatenation of complete words rather than just part of a word.

## Python Solution

```python
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(s)
        i = 0

        for word in words:
            for ch in word:
                if i < n and ch == s[i]:
                    i += 1
                else:
                    return False

            if i == n:
                return True

        return False
```

## C Solution

```c
bool isPrefixString(char* s, char** words, int wordsSize) {
    int n = strlen(s);
    int i = 0;

    for (int w = 0; w < wordsSize; w++) {
        for (int c = 0; words[w][c] != '\0'; c++) {
            if (i < n && words[w][c] == s[i])
                i++;
            else
                return false;
        }

        if (i == n)
            return true;
    }

    return false;
}
```

## Complexity Analysis

Let:
- `N` be the length of string `s`.
- `M` be the total number of characters across all strings in `words`.

| Complexity | Explanation |
|---|---|
| Time: O(N) | At most N matching characters are processed before returning, or a mismatch is encountered. |
| Space: O(1) | Only a few variables are used. No additional string or array is created. |

## Notes

- We don't need to concatenate the words into a separate string.
- The pointer `i` keeps track of how many characters have successfully matched.
- Returning `False` immediately on a mismatch avoids unnecessary comparisons.
- Checking `i == n` after each complete word ensures that the match ends at a word boundary.
- The bounds check `i < n` is important because the combined words might contain more characters than `s`.