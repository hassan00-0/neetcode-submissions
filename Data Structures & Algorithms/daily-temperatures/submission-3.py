class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        stack = []
        output = [0] * n

        for i, temp in enumerate(temperatures):
            while len(stack) > 0 and stack[-1][0] < temp:
                tempj, j = stack.pop()
                output[j] = i - j
            stack.append([temp, i])
        return output