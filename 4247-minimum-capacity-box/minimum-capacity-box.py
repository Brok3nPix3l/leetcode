class Solution:
    def minimumIndex(self, capacity: list[int], itemSize: int) -> int:
        best = (-1, float('inf'))

        for i, c in enumerate(capacity):
            if c < itemSize:
                continue
            
            if c == itemSize:
                return i
            
            if c < best[1]:
                best = (i, c)
        
        return best[0]