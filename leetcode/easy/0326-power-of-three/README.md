# Power of Three

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer `n`, return *`true` if it is a power of three. Otherwise, return `false`*.

An integer `n` is a power of three, if there exists an integer `x` such that `n == 3x`.

 

Original
Python3
 **Example 1:** 

```
Input: n = 27
Output: true
Explanation: 27 = 33

```

 **Example 2:** 

```
Input: n = 0
Output: false
Explanation: There is no x where 3x = 0.

```

 **Example 3:** 

```
Input: n = -1
Output: false
Explanation: There is no x where 3x = (-1).

```

 

 **Constraints:** 

- `-231 <= n <= 231 - 1`

 

 **Follow up:** Could you solve it without loops/recursion?

## Solution

**Language:** Python  
**Runtime:** 26 ms (beats 21.28%)  
**Memory:** 19.4 MB (beats 9.41%)  
**Submitted:** 2026-12-30T17:35:11.752Z  

```py
class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n==1:
            return True
        if n<=0 or n%3!=0:
            return False
        return self.isPowerOfThree(n//3)
        
```

---

[View on LeetCode](https://leetcode.com/problems/power-of-three/)