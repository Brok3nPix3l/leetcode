class Solution:
    def minAbsoluteDifference(self, nums: list[int]) -> int:
        mad = float('inf')
        i1 = i2 = None
        
        for i, num in enumerate(nums):
            if num == 1:
                i1 = i
                if i2 != None:
                    mad = min(mad, i1 - i2)

            elif num == 2:
                i2 = i
                if i1 != None:
                    mad = min(mad, i2 - i1)
        
        return mad if mad != float('inf') else -1