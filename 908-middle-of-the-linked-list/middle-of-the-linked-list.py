# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        c=0
        temp=head
        while temp!=None:
            temp=temp.next
            c+=1
        half=c//2
        temp=head
        for i in range(half):
            temp=temp.next
        return temp
        