from leetcode_py import ListNode


class Solution:
    # Time: O(n)
    # Space: O(1)
    def reverse_k_group(
        self, head: ListNode[int] | None, k: int
    ) -> ListNode[int] | None:
        if head is None or k == 1:
            return head

        tail = head
        dqueue = []

        for _ in range(k):
            if tail:
                dqueue.append(tail)
                tail = tail.next

        while len(dqueue) == k:
            while len(dqueue) >= 2:
                s1 = dqueue.pop(0)
                s2 = dqueue.pop()
                s1.val, s2.val = s2.val, s1.val

            dqueue.clear()

            for _ in range(k):
                if tail:
                    dqueue.append(tail)
                    tail = tail.next

        return head