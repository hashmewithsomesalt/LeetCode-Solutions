class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0

        single_ele = set(nums)
        answer = 1

        for x in single_ele:
            if x - 1 in single_ele:
                continue
            else:
                freq = 0
                while (x + 1 in single_ele):
                    freq += 1
                    x += 1
                answer = max(answer, 1 + freq)
        return answer