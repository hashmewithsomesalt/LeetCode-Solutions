class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        freq = {}
        n = len(strs)

        for i in range(n):
            myword = [0] * 26
            for j in range(len(strs[i])):
                index = ord(strs[i][j]) - ord('a')
                myword[index] += 1
            key = tuple(myword)
            if key in freq:
                freq[key].append(strs[i])
            else:
                freq[key] = [strs[i]]
        
        answer = list(freq.values())
        return answer
        
        