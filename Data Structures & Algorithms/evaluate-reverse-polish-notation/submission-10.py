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
        stack = []
        for token in tokens:
            if token not in ["+","-","/","*"]:
                stack.append(int(token))
            else:
                num1 = stack.pop()
                num2 = stack.pop()

                stack.append(self.calculator(num2, num1, token))
        return stack[0]