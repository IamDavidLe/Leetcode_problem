class Solution:
    def matchReplacement(
        self, s: str, sub: str, mappings: list[list[str]]
    ) -> bool:

        allowed = set()

        for old, new in mappings:
            allowed.add((old, new))

        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            valid = True

            for j in range(m):
                if sub[j] == s[i + j]:
                    continue

                if (sub[j], s[i + j]) not in allowed:
                    valid = False
                    break

            if valid:
                return True

        return False