class Solution:

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [1]*n
        prefix = nums[0]
        for i in range(1, n):
            result[i] = prefix
            prefix *= nums[i]
        postfix = nums[n-1]
        for i in range(n-2,-1,-1):
            result[i] *= postfix
            postfix *= nums[i]
        return result
