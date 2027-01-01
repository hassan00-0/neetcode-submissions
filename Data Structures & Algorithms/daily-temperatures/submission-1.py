class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        stack = []
        output = [0] * n

        for i in range(n):
            while len(stack) > 0 and stack[-1][0] < temperatures[i]:
                current = stack.pop()
                output[current[1]] = i - current[1]
            stack.append([temperatures[i], i])
        return output