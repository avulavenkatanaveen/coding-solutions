# Power of Two

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer `n`, return *`true` if it is a power of two. Otherwise, return `false`*.

An integer `n` is a power of two, if there exists an integer `x` such that `n == 2x`.

 

Original
Python3
 **Example 1:** 

```
Input: n = 1
Output: true
Explanation: 20 = 1

```

 **Example 2:** 

```
Input: n = 16
Output: true
Explanation: 24 = 16

```

 **Example 3:** 

```
Input: n = 3
Output: false

```

 

 **Constraints:** 

- `-231 <= n <= 231 - 1`

 

 **Follow up:** Could you solve it without loops/recursion?

## Solution

**Language:** Python  
**Runtime:** 2 ms (beats 19.05%)  
**Memory:** 19.3 MB (beats 7.00%)  
**Submitted:** 2026-12-30T17:31:36.278Z  

```py
class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n == 1:
            return True

        if n <= 0 or n % 2 != 0:
            return False

        return self.isPowerOfTwo(n // 2)
      
```

---

[View on LeetCode](https://leetcode.com/problems/power-of-two/)