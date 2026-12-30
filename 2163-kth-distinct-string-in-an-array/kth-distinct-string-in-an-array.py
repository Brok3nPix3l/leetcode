from collections import Counter

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        counts = Counter(arr)
        distinct = [word for word in arr if counts[word] == 1]

        if len(distinct) >= k:
            return distinct[k - 1]
        
        return ''