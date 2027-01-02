class Solution:
    def secondHighest(self, s: str) -> int:
        seen = sorted({int(ch) for ch in s if ch.isdigit()})
        return seen[-2] if len(seen) >= 2 else -1
     
