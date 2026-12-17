class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        freq = {}
        n = len(strs)

        for i in range(n):
            myword = "".join(sorted(strs[i]))
            if myword in freq:
                freq[myword].append(strs[i])
            else:
                freq[myword] = [strs[i]]
        
        answer = list(freq.values())
        return answer
        
        