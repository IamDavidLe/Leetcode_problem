class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        if len(s) < k:
            return 0

        count = {}
        for char in s:
            count[char] = 1 + count.get(char, 0)

        for char in s:
            if count[char] < k:
                return max(
                    self.longestSubstring(part, k)
                    for part in s.split(char)
                )

        return len(s)
