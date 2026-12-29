class Solution:
    def minAbsoluteDifference(self, nums: list[int]) -> int:
        mad = None
        
        for i, num_i in enumerate(nums):
            if num_i != 1:
                continue
            for j, num_j in enumerate(nums):
                if num_j != 2:
                    continue

                if mad == None:
                    mad = abs(i - j)
                else:
                    mad = min(mad, abs(i - j))
        
        return mad if mad != None else -1