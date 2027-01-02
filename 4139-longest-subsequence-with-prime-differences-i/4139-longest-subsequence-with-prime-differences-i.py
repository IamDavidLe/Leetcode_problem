class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        def isPrime(num):
            if num < 2:
                return False
            if num == 2:
                return True
                
            for i in range(2, num):
                if num % i == 0:
                    return False

            return True

        prime = [(nums[0], 0)]
        i = 1
        while i < len(nums):
            val = i - prime[-1][1]
            if isPrime(val):
                prime.append((nums[i], i))
            
            i += 1
        return len(prime)
