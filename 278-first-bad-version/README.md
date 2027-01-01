# [278. First Bad Version](https://leetcode.com/problems/first-bad-version/)

## Problem Overview

You are given `n` versions of a product, numbered from `1` to `n`.

At some point, a version becomes bad. Every version after the first bad version is also bad.

You are provided with an API:

```python
isBadVersion(version: int) -> bool
```

It returns:

- `True` if the version is bad.
- `False` if the version is good.

The task is to find the **first bad version** while minimizing the number of API calls.

The problem guarantees that at least one version is bad.

---

## 1. Brute Force — Linear Search

### Approach

The simplest approach is to check every version starting from version `1`.

For each version:

1. Call `isBadVersion(i)`.
2. If it returns `True`, we have found the first bad version.
3. Return that version immediately.

Since we check versions in increasing order, the first bad version we encounter must be the answer.

### Python Solution

```python
# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        for i in range(1, n + 1):
            if isBadVersion(i):
                return i

        return n
```

### Complexity Analysis

Let `n` be the total number of versions.

- **Time Complexity: O(n)** — In the worst case, we check all `n` versions before finding the first bad version.
- **Space Complexity: O(1)** — We only use a loop variable.

The solution works, but it can make too many API calls when `n` is large.

---

## 2. Optimized Approach — Binary Search

### Key Observation

The important property of this problem is that versions follow a predictable pattern:

- All versions before the first bad version are good.
- The first bad version and every version after it are bad.

For example, suppose the versions look like this:

```text
Version:    1   2   3   4   5   6   7   8   9   10
Status:     G   G   G   G   B   B   B   B   B   B
```

Here, version `5` is the first bad version.

Notice that the status is monotonic: once a version becomes bad, it never becomes good again.

This means we do not need to check every version. We can use **Binary Search** to eliminate half of the remaining search space at every step.

### Binary Search Intuition

We maintain two boundaries:

```python
low = 1
high = n
```

Our answer must always be inside the range `[low, high]`.

We calculate the middle version:

```python
mid = (low + high) // 2
```

There are two possible cases.

**Case 1: `isBadVersion(mid)` returns True**

The middle version is bad.

Since we are looking for the *first* bad version, the answer could be `mid` itself or somewhere before it.

Therefore, we move the right boundary:

```python
high = mid
```

We do not use `mid - 1` because `mid` itself could be the first bad version.

**Case 2: `isBadVersion(mid)` returns False**

The middle version is good.

Since every version before the first bad version must also be good, the answer cannot be at or before `mid`.

Therefore, we move the left boundary:

```python
low = mid + 1
```

### Python Solution

```python
# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        low, high = 1, n

        while low < high:
            mid = (low + high) // 2

            if isBadVersion(mid):
                high = mid
            else:
                low = mid + 1

        return low
```

---

## 3. Understanding the Binary Search With an Example

Suppose:

```text
n = 10
First bad version = 5
```

Initially:

```text
low = 1
high = 10
```

We repeatedly check the middle version.

| Step | Low | High | Mid | isBadVersion(mid) | Action |
|---|---:|---:|---:|---|---|
| 1 | 1 | 10 | 5 | True | `high = 5` |
| 2 | 1 | 5 | 3 | False | `low = 4` |
| 3 | 4 | 5 | 4 | False | `low = 5` |

Now:

```text
low = 5
high = 5
```

The loop stops because `low < high` is no longer true.

We return:

```python
return low
```

The answer is `5`.

### Why Do We Use `while low < high`?

We are searching for the first bad version, not just any bad version.

Our search range always contains the answer.

- When `mid` is bad, we keep `mid` as a possible answer by setting `high = mid`.
- When `mid` is good, we eliminate `mid` and everything before it by setting `low = mid + 1`.

We continue until only one candidate remains.

At that point:

```python
low == high
```

Since the remaining range contains the answer, that single remaining version must be the first bad version.

That is why we can directly return `low` without making another API call.

---

## 4. C Solution

The same binary search logic works in C.

```c
// The API isBadVersion is defined for you.
// bool isBadVersion(int version);

int firstBadVersion(int n) {
    long long low = 1, high = n;

    while (low < high) {
        long long mid = (low + high) / 2;

        if (isBadVersion(mid))
            high = mid;
        else
            low = mid + 1;
    }

    return low;
}
```

### Why Use `long long`?

We use `long long` for `low`, `high`, and `mid` to provide a wider integer range and avoid overflow in the middle calculation.

A common safer way to calculate the middle in general binary search implementations is:

```c
long long mid = low + (high - low) / 2;
```

This avoids adding `low` and `high` directly.

The API still accepts an `int`, and the final answer is also an `int`, as required by the problem.

---

## 5. Complexity Comparison

Let `n` be the total number of versions.

| Approach | Time Complexity | Space Complexity | API Calls |
|---|---|---|---|
| Brute Force | O(n) | O(1) | O(n) |
| Binary Search | O(log n) | O(1) | O(log n) |

Binary Search reduces the search space approximately by half after every API call.

For example, with 1,000,000 versions:

- Linear search could require up to 1,000,000 API calls.
- Binary search needs at most about 20 iterations.

This is especially important because the problem explicitly asks us to minimize API calls.

---

## 6. Key Takeaways

1. **Look for monotonic patterns:** When data follows a good-to-bad or false-to-true pattern, binary search may be useful.
2. **Maintain the search range carefully:** The answer must always remain inside `[low, high]`.
3. **Do not discard a possible answer:** When `mid` is bad, use `high = mid`, not `high = mid - 1`.
4. **Understand the loop condition:** `while low < high` allows the search to finish when exactly one candidate remains.
5. **Return the boundary:** Once `low == high`, the remaining candidate is the first bad version.

The main improvement is not just using Binary Search instead of a loop. It is recognizing that the problem's monotonic property lets us eliminate half of the possible answers with each API call.