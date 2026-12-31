class Solution:
    def distanceTraveled(self, mainTank: int, additionalTank: int) -> int:
        i = 1
        total = 0
        while i <= mainTank:
            if i % 5 == 0 and additionalTank > 0:
                mainTank += 1
                additionalTank -= 1
            
            total += 10
            i += 1
    
        return total