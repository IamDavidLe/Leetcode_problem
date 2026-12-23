import math
class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        a, b = 0, math.isqrt(c)
       
        while a <= b:
            curr_sum = a * a + b * b
            if curr_sum > c:
                b -= 1
            
            elif curr_sum < c:
                a += 1
            
            else:
                return True
            
        return False