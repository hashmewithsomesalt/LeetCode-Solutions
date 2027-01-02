class Solution:
    def secondHighest(self, s: str) -> int:
        first = -1
        second = -1

        for char in s:
            if (char.isnumeric()):
                num = int(char)
                if num > first:
                    second = first
                    first = num
                elif num < first and num > second:
                    second = num
        return second