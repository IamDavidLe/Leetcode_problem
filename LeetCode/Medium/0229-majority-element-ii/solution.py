class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        res = []
        appear = len(nums) // 3

        for num, freq in count.items():
            if freq > appear:
                res.append(num)
        
        return res
