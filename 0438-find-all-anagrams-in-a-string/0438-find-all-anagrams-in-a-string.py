class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        if len(p) > len(s):
            return []
        myanswer = []
        myfreq = [0] * 26

        for x in p:
            val = ord(x) - ord('a')
            myfreq[val] += 1
        
        current_freq = [0] * 26

        for i in range(len(p)):
            val = ord(s[i]) - ord('a')
            current_freq[val] += 1
        
        if current_freq == myfreq:
            myanswer.append(0)

        for i in range(1, len(s) - len(p) + 1):
            removed_val = ord(s[i - 1]) - ord('a')
            current_freq[removed_val] -= 1

            added_val = ord(s[i + len(p) - 1]) - ord('a')
            current_freq[added_val] += 1

            if current_freq == myfreq:
                myanswer.append(i)

        return myanswer