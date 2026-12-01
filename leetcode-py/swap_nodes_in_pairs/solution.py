from leetcode_py import ListNode


class Solution:
    # Time: O(n)
    # Space: O(1)
    def swap_pairs(self, head: ListNode[int] | None) -> ListNode[int] | None:
        tail = head

        while tail and tail.next:
            next_sibling = tail.next
            next_sibling.val, tail.val = tail.val, next_sibling.val
            tail = next_sibling.next
            
        return head