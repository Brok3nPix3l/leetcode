from collections import Counter

class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        counts = Counter(int(d) for d in str(n))

        return sum(k * v for k, v in counts.items())