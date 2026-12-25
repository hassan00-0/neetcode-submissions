class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        numbers = sorted(nums)
        result = []
        n = len(numbers)
        for i in range(n - 1):
            if numbers[i] > 0:
                continue
            if i>0 and numbers[i] == numbers[i-1]:
                continue
            l = i + 1
            r = n - 1

            while l < r:
                total = numbers[i] + numbers[l] + numbers[r]
                if total == 0:
                    result.append([numbers[i],numbers[l],numbers[r]])
                    l += 1
                    r -= 1
                    while l < r and numbers[l] == numbers[l - 1]:
                        l += 1
                    while l < r and numbers[r] == numbers[r + 1]:
                        r -= 1
                elif total > 0:
                    r -= 1             
                else:
                    l += 1
        return result