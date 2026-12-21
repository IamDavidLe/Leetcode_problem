class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        res = [0] * len(temperatures)
        stack = [] # tuple of (temp, index)
        for i in range(len(temperatures)):
            while stack and stack[-1][0] < temperatures[i]:
                val, idx = stack.pop()
                res[idx] = i - idx
            
            if not stack or stack[-1][0] >= temperatures[i]:
                stack.append((temperatures[i], i))
        
        return res

            
            
