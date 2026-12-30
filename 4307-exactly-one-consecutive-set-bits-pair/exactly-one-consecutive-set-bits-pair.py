class Solution:
    def consecutiveSetBits(self, n: int) -> bool:
        found_set_bit_pair = False
        s = bin(n)[2:]
        
        for i in range(len(s) - 1):
            if s[i] == '1' and s[i + 1] == '1':
                if found_set_bit_pair:
                    return False
                
                found_set_bit_pair = True
        
        return found_set_bit_pair