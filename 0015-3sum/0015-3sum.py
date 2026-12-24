class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        is_triplet = set()
        n = len(nums)

        for i in range(n):
            is_present = set()
            for j in range(i + 1, n):
                x = - (nums[i] + nums[j])
                if x in is_present:
                    mytriplet = [nums[i], nums[j], x]
                    mytriplet.sort()
                    is_triplet.add(tuple(mytriplet))
                is_present.add(nums[j])
        
        return [list(x) for x in is_triplet]