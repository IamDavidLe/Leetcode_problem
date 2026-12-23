class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        current = 0
        ans = 0

        for i, char in enumerate(s):
            prev = last.get(char, -1)

            current += i - prev
            ans += current

            last[char] = i

        return ans