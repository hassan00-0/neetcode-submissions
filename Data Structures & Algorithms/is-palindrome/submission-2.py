class Solution:
    def isPalindrome(self, s: str) -> bool:
        high = len(s) - 1
        low = 0
        while high > low:
            if not s[low].isalnum() or not s[high].isalnum():
                if not s[low].isalnum():
                    low += 1
                if not s[high].isalnum():
                    high -= 1
            else:
                if s[low].lower() != s[high].lower():
                    return False
                high -= 1
                low += 1
        return True