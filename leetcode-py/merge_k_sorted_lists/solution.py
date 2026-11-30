from leetcode_py import ListNode


class Solution:
    # Time: O(?)
    # Space: O(?)

    def merge_2_lists(self, l1: ListNode[int] | None, l2: ListNode[int] | None) -> ListNode[int] | None:
        if l1 is None:
            return l2

        if l2 is None:
            return l1

        head = None

        if l1.val <= l2.val:
            head = l1
            l1 = l1.next
        else:
            head = l2
            l2 = l2.next

        tail = head

        while l1 and l2:
            if l1.val <= l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next

            tail = tail.next

        if l1:
            tail.next = l1
        elif l2:
            tail.next = l2

        return head       

    def merge_k_lists(self, lists: list[ListNode[int] | None]) -> ListNode[int] | None:
        if len(lists) == 0:
            return None
        elif len(lists) == 1:
            return lists[0]

        cleared_lists = filter(None, lists)
        l1 = next(cleared_lists, None)
        l2 = next(cleared_lists, None)
        l3 = next(cleared_lists, None)
        merged = self.merge_2_lists(l1, l2)

        while l3:
            merged = self.merge_2_lists(merged, l3) 
            l3 = next(cleared_lists, None)
        
        return merged