class Solution:
    def isHappy(self, x: int) -> bool:
        def sum_of_sqr_of_digit(n):
            value = 0
            while n > 0:
                value += (n % 10) ** 2
                n //= 10
            return value

        is_repeating = set()
        while x not in is_repeating:
            is_repeating.add(x)
            x = sum_of_sqr_of_digit(x)
            if x == 1:
                return True
        return False