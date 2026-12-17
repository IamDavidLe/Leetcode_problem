class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for c in s:
            if not stack or c != stack[-1]:
                stack.append(c)
            
            elif stack and c == stack[-1]:
                stack.pop()


        return ''.join(stack)