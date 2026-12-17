class Solution:
    def triangleNumber(self, nums: list[int]) -> int:
        count = 0
        n = len(nums)
        p1 = 0
        nums.sort()

        while p1 < n - 2:
            p2 = p1 + 1

            while p2 < n - 1:
                target = nums[p1] + nums[p2]

                # Binary Search
                left = p2 + 1
                right = n

                while left < right:
                    mid = (left + right) // 2

                    if nums[mid] < target:
                        left = mid + 1
                    else:
                        right = mid

                count += left - p2 - 1

                p2 += 1

            p1 += 1

        return count