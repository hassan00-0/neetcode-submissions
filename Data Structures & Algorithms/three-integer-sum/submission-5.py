class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        answer = []
        ordered = sorted(nums)
        n = len(nums)

        for i in range(n - 1):
            if i > 0 and ordered[i] == ordered[i-1]:
                continue
            if ordered[i] > 0:
                continue

            low = i + 1
            high = n - 1
            
            while low < high:
                if ordered[low] + ordered[high] +ordered[i]> 0:
                    high -= 1
                elif ordered[low] + ordered[high] +ordered[i]< 0:
                    low += 1
                else:
                    answer.append([ordered[i],ordered[low],ordered[high]])
                    low += 1
                    high -= 1
                    while low < high and ordered[low - 1] == ordered[low]:
                        low += 1
                    while low < high and ordered[high ] == ordered[high + 1]:
                        high -= 1
        return answer