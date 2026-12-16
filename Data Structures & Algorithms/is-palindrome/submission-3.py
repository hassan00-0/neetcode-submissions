class Solution:
    def isPalindrome(self, s: str) -> bool:
        high = len(s) - 1
        low = 0
        while high > low:
            while high > low and not s[low].isalnum():
                low += 1
            while high > low and not s[high].isalnum():
                high -= 1
            if s[low].lower() != s[high].lower():
                return False

            low += 1
            high -= 1
        return True