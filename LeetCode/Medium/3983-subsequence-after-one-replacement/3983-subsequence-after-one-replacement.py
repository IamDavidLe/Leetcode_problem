class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(s)

        if m > len(t):
            return False

        dp0 = dp1 = 0

        for c in t:
            old_dp0 = dp0

            # Match without replacement
            if dp0 < m and s[dp0] == c:
                dp0 += 1

            # Continue matching with at most one replacement
            if dp1 < m and s[dp1] == c:
                dp1 += 1

            # Use replacement at the current character
            dp1 = max(dp1, old_dp0 + 1)

            if dp1 >= m:
                return True

        return dp1 >= m