class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        answer = []
        ordered = sorted(nums)
        n = len(nums)
        seen = set()
        for i in range(n - 1):
            low = i + 1
            high = n - 1
            while low < high:
                if ordered[low] + ordered[high] +ordered[i]> 0:
                    high -= 1
                elif ordered[low] + ordered[high] +ordered[i]< 0:
                    low += 1
                else:
                    result = (ordered[i],ordered[low],ordered[high])
                    if result not in seen:
                        seen.add(result)
                        answer.append([ordered[i],ordered[low],ordered[high]])
                    low += 1
                    high -= 1
        return answer