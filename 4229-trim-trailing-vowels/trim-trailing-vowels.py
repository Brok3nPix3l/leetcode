class Solution:
    def trimTrailingVowels(self, s: str) -> str:
        for i, c in enumerate(s[::-1]):
            if c not in 'aeiou':
                return s[:len(s) - i]
        
        return ''