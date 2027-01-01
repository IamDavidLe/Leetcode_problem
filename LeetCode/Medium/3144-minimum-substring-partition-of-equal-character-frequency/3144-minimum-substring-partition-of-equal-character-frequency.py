class Solution:
    def minimumSubstringsInPartition(self, s: str) -> int:
        n = len(s)
        dp = [float('inf')] * (n + 1)
        dp[0] = 0 # empty substring

        for i in range(1, n + 1):
            freq = {}
            max_freq = 0

            for j in range(i - 1, -1, -1):
                char = s[j]
                freq[char] = 1 + freq.get(char, 0)
                max_freq = max(max_freq, freq[char])

                if max_freq * len(freq) == i - j:
                    dp[i] = min(dp[i], dp[j] + 1)
        
        return dp[n]
