class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        count = {}
        l, r = 0, 0
        longest = 0
        while r < len(s):           
            count[s[r]] = count.get(s[r], 0 ) + 1
            while count[s[r]] > 2:
                count[s[l]] -= 1
                if count[s[l]] == 0:
                    del count[s[l]]
                l += 1
            
            longest = max(longest, r - l + 1)
            r += 1
            
        return longest