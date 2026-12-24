class Solution:
    def waysToSplitArray(self, nums: list[int]) -> int:
        total_sum = sum(nums[1:])
        n = len(nums)
        current = nums[0]
        count = 0

        for i in range(1, n):
            if current >= total_sum:
                count += 1
            current += nums[i]
            total_sum -= nums[i]
        return count