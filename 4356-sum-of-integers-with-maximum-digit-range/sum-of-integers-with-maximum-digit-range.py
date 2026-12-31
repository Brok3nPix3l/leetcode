from functools import cache

class Solution:
    def maxDigitRange(self, nums: list[int]) -> int:
        max_digit_range = max((digit_range(num) for num in nums))
        
        return sum(num for num in nums if digit_range(num) == max_digit_range)

@cache
def digit_range(num: int) -> int:
    max_digit = max((int(c) for c in str(num)))
    min_digit = min((int(c) for c in str(num)))

    return max_digit - min_digit