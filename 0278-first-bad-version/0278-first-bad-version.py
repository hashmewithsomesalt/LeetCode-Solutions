# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        start = 1
        end = n
        while (start <= n):
            mid = (start + end) // 2
            if (mid == 1 and isBadVersion(mid)):
                return 1
            if (isBadVersion(mid) and isBadVersion(mid - 1)):
                end = mid - 1
            elif (isBadVersion(mid) == False):
                start = mid + 1
            else:
                return mid

        