class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        is_jewel = set()
        count = 0 

        for jewel in jewels:
            is_jewel.add(jewel)
        
        for stone in stones:
            if stone in is_jewel:
                count += 1
        return count