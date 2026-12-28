from collections import Counter

class Solution:
    def minDistinctFreqPair(self, nums: list[int]) -> list[int]:
        c = Counter(nums)
        sorted_distinct_nums = sorted(set(nums))
        m = sorted_distinct_nums[0]
        for num in sorted_distinct_nums[1:]:
            if c[num] == c[m]:
                continue
            
            return [m, num]
        
        return [-1, -1]