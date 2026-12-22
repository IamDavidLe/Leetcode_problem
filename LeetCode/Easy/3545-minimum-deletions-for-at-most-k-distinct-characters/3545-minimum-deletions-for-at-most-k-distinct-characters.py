from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = Counter(s)
        deletion = 0
        n = len(count.keys())
        sorted_freq = sorted(list(count.values()),reverse = True)
        while n > k:
            deletion += sorted_freq.pop()
            n -= 1
        
        return deletion