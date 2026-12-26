# Palindrome Linked List

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given the `head` of a singly linked list, return `true` *if it is a **palindrome** or* `false` *otherwise*.

 

 **Example 1:** 

```
Input: head = [1,2,2,1]
Output: true

```

 **Example 2:** 

```
Input: head = [1,2]
Output: false

```

 

 **Constraints:** 

- The number of nodes in the list is in the range `[1, 105]`.
- `0 <= Node.val <= 9`

 

 **Follow up:** Could you do it in `O(n)` time and `O(1)` space?

## Solution

**Language:** Python  
**Runtime:** 19 ms (beats 89.06%)  
**Memory:** 53.6 MB (beats 13.41%)  
**Submitted:** 2026-12-26T05:24:01.340Z  

```py
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        temp=head
        l=[]
        while temp:
            l.append(temp.val)
            temp=temp.next
        return l==l[::-1]

        
```

---

[View on LeetCode](https://leetcode.com/problems/palindrome-linked-list/)