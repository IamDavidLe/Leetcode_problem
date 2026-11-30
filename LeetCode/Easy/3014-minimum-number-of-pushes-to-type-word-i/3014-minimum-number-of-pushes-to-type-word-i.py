class Solution:
    def minimumPushes(self, word: str) -> int:
        count = 0
        index = 0
        increase = 1
        while index < len(word):
            index += 1
            count += increase
            if index % 8 == 0:
                increase += 1
        
        return count 

