class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros = 0
        result = []

        for num in nums:
            if num == 0:
                zeros += 1

            if zeros > 1:
                return [0] * len(nums)

        product = 1
        for num in nums:
            if num != 0:
                product *= num

        for num in nums:
            if num != 0 and zeros != 0:
                result.append(0)
            elif num != 0 and zeros == 0:
                result.append(product // num)
            else:
                result.append(product)

        return result