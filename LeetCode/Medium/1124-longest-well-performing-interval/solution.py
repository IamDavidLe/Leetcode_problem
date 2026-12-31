class Solution:
    def longestWPI(self, hours: list[int]) -> int:
        prefix = 0
        seen = {}
        res = 0

        for i, hour in enumerate(hours):
            prefix += 1 if hour > 8 else -1

            if prefix > 0:
                res = i + 1

            elif prefix - 1 in seen:
                res = max(res, i - seen[prefix - 1])

            if prefix not in seen:
                seen[prefix] = i

        return res
