class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        char_to_int = {
            '0': 0, '1': 1, '2': 2, '3': 3, '4': 4,
            '5': 5, '6': 6, '7': 7, '8': 8, '9': 9
        }

        l = len(num1) - 1
        r = len(num2) - 1
        carry = 0
        res = []

        while l >= 0 or r >= 0 or carry > 0:
            val1 = char_to_int[num1[l]] if l >= 0 else 0
            val2 = char_to_int[num2[r]] if r >= 0 else 0 

            val = val1 + val2 + carry
            res.append(str(val % 10))
            carry = val // 10
            
            l -= 1
            r -= 1
        
        return ''.join(reversed(res))