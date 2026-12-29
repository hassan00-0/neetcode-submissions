class Solution:
    def isValid(self, s: str) -> bool:
        values = {"}" : "{","]" : "[",")" : "("}
        stack = []
        for i in s:
            if i not in values:
                stack.append(i)
            else:
                if not stack:
                    return False
                if stack.pop() != values[i]:
                    return False
        return len(stack)==0