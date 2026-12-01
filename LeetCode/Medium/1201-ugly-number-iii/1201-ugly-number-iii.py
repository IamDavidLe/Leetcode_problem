from math import lcm

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(a, b, c)

        def count(x):
            return (
                x // a + x // b + x // c
                - x // ab - x // ac - x // bc
                + x // abc
            )

        left = 1
        right = n * min(a, b, c)

        while left < right:
            mid = (left + right) // 2

            if count(mid) < n:
                left = mid + 1
            else:
                right = mid

        return left