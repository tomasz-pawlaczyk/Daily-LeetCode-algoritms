# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Poprawne. Traktujemy jak dodawanie w słupku
# class Solution(object):
#     def addTwoNumbers(self, l1, l2):

#         head = ListNode((l2.val + l1.val) % 10)
#         current = head
#         carry = (l2.val + l1.val) // 10
#         l1 = l1.next
#         l2 = l2.next

#         while l1 is not None or l2 is not None or carry != 0:
#             suma = 0
#             if l2 is not None and l1 is not None:
#                 suma = (l1.val + l2.val + carry) % 10
#                 carry = (l1.val + l2.val + carry) // 10
#                 l1 = l1.next
#                 l2 = l2.next
#             elif l1 is None and l2 is not None:
#                 suma = (l2.val + carry) % 10
#                 carry = (l2.val + carry) // 10
#                 l2 = l2.next
#             elif l2 is None and l1 is not None:
#                 suma = (l1.val + carry) % 10
#                 carry = (l1.val + carry) // 10
#                 l1 = l1.next
#             else:
#                 suma = carry
#                 carry = 0
            
#             new_node = ListNode(suma)
#             current.next = new_node
#             current = new_node

#         return head


# Wersja wzorcowa
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode()
        current = dummy
        carry = 0

        while l1 is not None or l2 is not None or carry != 0:
            total = carry
            if l1 is not None:
                total += l1.val
                l1 = l1.next
            if l2 is not None:
                total += l2.val
                l2 = l2.next

            carry = total // 10
            current.next = ListNode(total % 10)
            current = current.next

        head = dummy.next
        return head



# Moje, chujowe jak tylko możliwe
# class Solution(object):
#     def addTwoNumbers(self, l1, l2):
#         """
#         :type l1: Optional[ListNode]
#         :type l2: Optional[ListNode]
#         :rtype: Optional[ListNode]
#         """
        
#         a, b = 0, 0
#         mnoznik = 1
#         while l1 != None:
#             a += mnoznik * l1.val 
#             mnoznik *= 10
#             l1 = l1.next

#         mnoznik = 1
#         while l2 != None:
#             b += mnoznik * l2.val 
#             mnoznik *= 10
#             l2 = l2.next

#         suma = a + b

#         head = ListNode(suma%10)
#         suma //= 10
#         current = head
#         while suma != 0:
#             next_node = ListNode()
#             current.next = next_node
#             current = current.next
#             current.val = suma % 10
#             suma //= 10

#         return head

