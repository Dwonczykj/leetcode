# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # to swap two nodes, requires 
        node = head
        if node == None:
            return None
        if node.next == None:
            return node
        head = node.next

        one,two,three = node, node.next, node.next.next
        two.next,one.next = one,self.swapPairs(three)
                        
        return head
