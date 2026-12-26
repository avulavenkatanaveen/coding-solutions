# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def naveen(head):
    s=""
    if head==None:
        return s
    temp=head
    while temp!=None:
        s+=str(temp.val)
        temp=temp.next
    return s

class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        s=naveen(head)
        return int(s,2)
        

        