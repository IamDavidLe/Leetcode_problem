class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        check = []

        for word in words:
            check.append(word)
            current = ''.join(check)

            if len(current) == len(s):
                return current == s

            elif len(current) > len(s):
                return False

        return False