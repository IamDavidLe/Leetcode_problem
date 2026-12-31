class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        i = 0
        while i < n:
            shift = nums.pop()
            nums.insert(n - i, shift)
            i += 1
        
        return nums