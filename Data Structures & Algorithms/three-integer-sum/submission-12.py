class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        numbers = sorted(nums)
        n = len(numbers)
        result = []

        for i in range(n - 2):
            if numbers[i] > 0:
                break
            if i > 0 and numbers[i] == numbers[i-1]:
                continue
            j = i + 1
            k = n - 1
            while j < k:
                total = numbers[i] + numbers[j] + numbers[k]
                if total == 0:
                    result.append([numbers[i],numbers[j],numbers[k]])
                    j += 1
                    k -= 1
                    while j < k and numbers[j] == numbers[j-1]:
                        j += 1
                    while j < k and numbers[k] == numbers[k+1]:
                        k -= 1
                elif total < 0:
                   j += 1
                else:
                    k -= 1
        return result