class Solution:
    def isValid(self, word: str) -> bool:
        if len(word) < 3:
            return False

        vowel = False
        consonant = False
        for ch in word:
            if not ch.isalnum():
                return False
            
            if ch.isalpha():
                if ch.lower() in 'aeiou':
                    vowel = True
                
                else:
                    consonant = True
        
        return vowel and consonant