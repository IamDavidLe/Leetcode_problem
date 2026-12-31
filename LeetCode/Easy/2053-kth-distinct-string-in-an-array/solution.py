class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = {}
        for ch in arr:
            count[ch] = 1 + count.get(ch, 0)
        
        i = 0
        for ch, freq in count.items():
            if freq == 1:
                i += 1
            
            if i == k:
                return ch 
        
        return ""
