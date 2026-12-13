class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        isnote = {}

        for i in range(len(ransomNote)):
            isnote[ransomNote[i]] = isnote.get(ransomNote[i], 0) + 1
        
        for i in range(len(magazine)):
            if magazine[i] in isnote:
                isnote[magazine[i]] -= 1
        
        for value in isnote.values():
            if value > 0:
                return False
        return True

