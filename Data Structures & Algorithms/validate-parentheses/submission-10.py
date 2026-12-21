class Solution:
    def isValid(self, s: str) -> bool:
        values = {"}" : "{","]" : "[",")" : "("}
        stack = []
        for char in s:
            if char not in values:
                stack.append(char)
            else:
                if len(stack) == 0 or stack.pop() != values[char]:
                    return False
        return len(stack) == 0