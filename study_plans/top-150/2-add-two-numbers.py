# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def valR(val:int):
    return (val, 0) if val < 10 else (val-10, 1)
class Solution:
    def recursively(self, n1: Optional[ListNode], n2: Optional[ListNode], r: int):
        if n1 == None and n2==None:
            return None if r == 0 else ListNode(r, None)
        n1n = None if n1 == None else n1.next
        n2n = None if n2 == None else n2.next
        val,rn=valR((0 if n1 == None else n1.val)+(0 if n2 == None else n2.val)+r)
        return ListNode(val, next=self.recursively(n1n, n2n, rn))
        
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        return self.recursively(l1, l2, 0)
        