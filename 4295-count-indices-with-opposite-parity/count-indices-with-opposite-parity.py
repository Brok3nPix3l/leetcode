class Solution:
    def countOppositeParity(self, nums: list[int]) -> list[int]:
        n = len(nums)
        odd_count = 0
        even_count = 0
        ans = [0] * n
        
        for i, num in enumerate(nums[-1::-1]):
            idx = n - 1 - i
            if num % 2 == 0:
                even_count += 1
                ans[idx] = odd_count
            else:
                odd_count += 1
                ans[idx] = even_count
        
        return ans