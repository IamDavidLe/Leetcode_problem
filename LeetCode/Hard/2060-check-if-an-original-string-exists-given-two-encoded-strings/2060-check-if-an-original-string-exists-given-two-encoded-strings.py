from functools import cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @cache
        def dfs(i, j, diff):

            # Base case
            if i == n and j == m:
                return diff == 0

            # Case 1: Read numbers from s1
            if diff <= 0:
                num = 0

                for k in range(i, n):
                    if not s1[k].isdigit():
                        break

                    num = num * 10 + int(s1[k])

                    if dfs(k + 1, j, diff + num):
                        return True

            # Case 2: Read numbers from s2
            if diff >= 0:
                num = 0

                for k in range(j, m):
                    if not s2[k].isdigit():
                        break

                    num = num * 10 + int(s2[k])

                    if dfs(i, k + 1, diff - num):
                        return True

            # Case 3: s1 has extra characters
            if diff > 0:
                if j < m and s2[j].isalpha():
                    return dfs(i, j + 1, diff - 1)

            # Case 4: s2 has extra characters
            elif diff < 0:
                if i < n and s1[i].isalpha():
                    return dfs(i + 1, j, diff + 1)

            # Case 5: Both strings are balanced
            else:
                if (i < n and j < m
                        and s1[i].isalpha()
                        and s1[i] == s2[j]):
                    return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)