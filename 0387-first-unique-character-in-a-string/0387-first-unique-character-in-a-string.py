class Solution:
    def firstUniqChar(self, s: str) -> int:
        isunique = {}

        for ch in s:
            isunique[ch] = isunique.get(ch, 0) + 1
        
        for i in range(len(s)):
            if isunique[s[i]] == 1:
                return i
        return -1