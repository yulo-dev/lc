# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy = ListNode()
        head = dummy

        l1_head = l1
        l2_head = l2
        carry = 0

        while l1_head or l2_head or carry:
            l1_val = l1_head.val if l1_head else 0
            l2_val = l2_head.val if l2_head else 0

            tot = l1_val + l2_val + carry
            carry = tot // 10
            digit = tot % 10

            head.next = ListNode(digit)

            head = head.next
           
            if l1_head:
                l1_head = l1_head.next
            if l2_head:
                l2_head = l2_head.next

        return dummy.next


  