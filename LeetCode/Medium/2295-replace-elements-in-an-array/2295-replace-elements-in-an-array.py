class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        locations = {num : idx for idx, num in enumerate(nums)}
        for num1, num2 in operations:
            nums[locations[num1]] = num2
            locations[num2] = locations[num1]
        return nums
