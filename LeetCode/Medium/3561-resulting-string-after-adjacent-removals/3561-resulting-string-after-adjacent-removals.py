class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for c in s:
            if not stack:
                stack.append(c)
                continue

            elif stack and (abs(ord(c) - ord(stack[-1])) == 1 or
                            abs(ord(c) - ord(stack[-1])) == 25):
                stack.pop()
                continue
            
            stack.append(c)

        return ''.join(stack)