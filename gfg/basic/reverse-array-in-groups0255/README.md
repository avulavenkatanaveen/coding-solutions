# Reverse Array in Groups

![Difficulty](https://img.shields.io/badge/Difficulty-Basic-red)

## Problem

Given an integer array  **arr[]** and an integer  **k**, reverse every consecutive group of k elements. If fewer than k elements remain at the end, reverse all of them.

 **Examples:** 

```
Input: arr[] = [1, 2, 3, 4, 5], k = 3
Output: [3, 2, 1, 5, 4]
Explanation: First group consists of elements 1, 2, 3. Second group consists of 4, 5.
```

```
Input: arr[] = [5, 6, 8, 9], k = 5
Output: [9, 8, 6, 5]
Explnation: Since k is greater than the number of remaining elements, the entire array is reversed.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-14T15:29:35.204Z  

```py
class Solution:

    def reverseInGroups(self, arr, k):
        n = len(arr)
        for i in range(0, n, k):
            left = i

            # Determine the right point for the current sub-array.
            right = min(i + k, n) - 1

            # Reverse the sub-array from arr[left] to arr[right].
            while left < right:
                arr[left], arr[right] = arr[right], arr[left]
                left += 1
                right -= 1

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/reverse-array-in-groups0255/1)