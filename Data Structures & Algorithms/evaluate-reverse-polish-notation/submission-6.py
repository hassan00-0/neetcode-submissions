class Solution:
    def calculator(self,num1, num2, operation):
        if operation == "+":
            return num1 + num2
        elif operation == "-":
            return num1 - num2
        elif operation == "*":
            return num1 * num2
        elif operation == "/":
            return int(num1 / num2)

    def evalRPN(self, tokens: List[str]) -> int:
        n = len(tokens)
        stack = []
        for i in tokens:
            if i not in ["+", "-", "/", "*"]:
                stack.append(int(i))
            else:
                num1 = stack.pop()
                num2 = stack.pop()
                result = self.calculator(num2,num1,i)
                stack.append(result)
        return stack[0]