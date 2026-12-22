class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        numbers = sorted(nums)
        result = []
        n = len(numbers)
        for i in range(n - 1):
            if numbers[i] > 0:
                continue
            if i>0 and numbers[i-1] == numbers[i]:
                continue
            l = i + 1
            r = n - 1
            while l < r:
                sum = numbers[l] + numbers[r] + numbers[i]
                if sum == 0:
                    result.append([numbers[l],numbers[r],numbers[i]])
                    l += 1
                    r -= 1

                    while l < r and numbers[l] == numbers[l-1]:
                        l += 1

                    while l < r and numbers[r] == numbers[r+1]:
                        r -= 1
                elif sum > 0:
                    r -= 1
                else:
                    l += 1
        return result