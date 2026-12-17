class Solution:
    def clumsy(self, n: int) -> int:
        stack = [n]
        op = 0
        for i in range(n - 1, 0, -1):
            if op == 0:
                stack[-1] *= i
            
            if op == 1:
                stack[-1] = int(stack[-1] / i)
            
            if op == 2:
                stack.append(i)
            
            if op == 3:
                stack.append(-i)

            op = (op + 1) % 4
        
        return sum(stack)