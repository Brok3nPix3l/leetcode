from collections import Counter

class Solution:
    def minDistinctFreqPair(self, nums: list[int]) -> list[int]:
        c = Counter(nums)
        sorted_distinct_nums = sorted(set(nums))
        for num in sorted_distinct_nums[1:]:
            if c[num] == c[sorted_distinct_nums[0]]:
                continue
            
            return [sorted_distinct_nums[0], num]
        
        return [-1, -1]