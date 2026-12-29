# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        temp=ListNode(0)
        temp.next=head
        pre=temp
        cur=head
        while cur:
            if cur.val==val:
                pre.next=cur.next
            else:
                pre=cur 
            cur=cur.next
        return temp.next


        