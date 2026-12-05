class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        freq = [[] for i in range(n+1)]
        count = {}
        for num in nums:
            count[num] = count.get(num,0) + 1
        for num,c in count.items():
            freq[c].append(num)

        result = []
        for i in range(n,0,-1):
            for num in freq[i]:
                result.append(num)
                if len(result) == k:
                    return result
