class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        from collections import Counter 
        count = Counter(bulbs)
        return [value for value in sorted(count) if count[value] % 2]