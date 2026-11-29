import string
class Solution:
    def smallestPalindrome(self, s: str) -> str:
        n = len(s)
        count = Counter(s[:n >> 1])
        half = ''.join(c * count[c] for c in string.ascii_lowercase)
        mid = s[n >> 1] if n & 1 else ''

        return half + mid + half[::-1]