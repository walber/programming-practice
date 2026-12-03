class Solution:
    # Time: O(n)
    # Space: O(1)
    def remove_duplicates(self, nums: list[int]) -> int:
        nums_len = len(nums)
        
        if nums_len <= 1:
            return 1

        m = None

        for i in range(nums_len):
            if nums[i] == m:
                nums[i] = None
            else:
                m = nums[i]

        j = 0
        non_duplicates = 0
        
        while j < nums_len:
            if nums[j] is None:
                while j < nums_len and nums[j] is None:
                    nums.pop(j)
                    nums_len -= 1
            else:
                non_duplicates += 1
                j += 1

        return non_duplicates