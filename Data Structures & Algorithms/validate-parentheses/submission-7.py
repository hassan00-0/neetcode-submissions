class Solution:
    def isValid(self, s: str) -> bool:
        values = {"(" : ")", "[" : "]", "{":"}"}
        stack = []
        for i in s:
            if i in values:
                stack.append(i)
            else:
                if len(stack) == 0:
                    return False
                for j,k in values.items():
                    if k == i and stack.pop() != j:
                        return False
        
        return len(stack) == 0