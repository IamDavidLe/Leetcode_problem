class Solution:
    def minimumPushes(self, word: str) -> int:
        unique = Counter(list(word))
        sorted_freq = dict(sorted(unique.items(), key = lambda x: -x[1]))
        count, increase, index = 0, 1, 0
        for c in sorted_freq.values():
            index += 1
            count += increase * c 
            if index % 8 == 0:
                increase += 1
        
        return count
