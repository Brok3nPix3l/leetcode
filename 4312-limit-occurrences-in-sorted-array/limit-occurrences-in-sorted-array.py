from collections import defaultdict

class Solution:
    def limitOccurrences(self, nums: list[int], k: int) -> list[int]:
        seen = defaultdict(int)
        ans = []
        
        for num in nums:
            if seen[num] == k:
                continue
            
            seen[num] += 1
            ans.append(num)
        
        return ans