class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        count = {}

        for num1 in nums1:
            count[num1] = 1 + count.get(num1, 0)

        res = []

        for num2 in nums2:
            if num2 in count:
                count[num2] -= 1
                res.append(num2)

                if count[num2] == 0:
                    del count[num2]

        return res
