class Solution:
    # Time: O(?)
    # Space: O(?)
    def remove_element(self, nums: list[int], val: int) -> int:
        i = 0
        nums_len = len(nums)

        while i < nums_len:
            if nums[i] == val:
                nums.pop(i)
                nums_len -= 1
            else:
                i += 1

        return nums_len