class Solution:
    def isValid(self, s: str) -> bool:
        values = {")": "(", "]": "[", "}": "{"}
        stack = []
        for i in s:
            if i not in values:
                stack.append(i)
            elif not stack or stack.pop() != values[i]:
                return False
        
        return len(stack) == 0