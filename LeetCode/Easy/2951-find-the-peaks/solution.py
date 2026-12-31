class Solution:
    def findPeaks(self, mountain: List[int]) -> List[int]:
        res = []
        up = False

        for i in range(1, len(mountain)):
            if up is False and mountain[i] > mountain[i-1]:
                up = True
            
            elif up and mountain[i] == mountain[i-1]:
                up = False
                
            elif up and mountain[i] < mountain[i-1]:
                up = False
                res.append(i-1)
        
        return res
