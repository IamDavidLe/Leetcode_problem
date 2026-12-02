class Solution:
    def minimumDeletions(self, nums: list[int]) -> int:
        n = len(nums)
        index_min = nums.index(min(nums))
        index_max = nums.index(max(nums))

        left = min(index_min, index_max)
        right = max(index_min, index_max)

        delete_left = right + 1
        delete_right = n - left
        delete_both = (left + 1) + (n - right)

        return min(delete_left, delete_right, delete_both)

        