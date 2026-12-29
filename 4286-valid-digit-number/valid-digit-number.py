class Solution:
    def validDigit(self, n: int, x: int) -> bool:
        sn = str(n)
        sx = str(x)
        return sx in sn and sn[0] != sx