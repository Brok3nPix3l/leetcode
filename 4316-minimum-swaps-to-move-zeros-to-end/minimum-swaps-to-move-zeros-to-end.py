class Solution:
    def minimumSwaps(self, nums: list[int]) -> int:
        zero_count = nums.count(0)
        swaps = 0

        for d in nums[:len(nums) - 1 - zero_count:-1]:
            if d != 0:
                swaps += 1
        
        return swaps