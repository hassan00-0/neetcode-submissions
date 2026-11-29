class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros = set()
        result = []
        have_zero = False
        # add all the index of 0s
        for i, num in enumerate(nums):
            if num == 0:
                if len(zeros) == 0:
                    zeros.add(i)
                    have_zero = True
                else:
                    return [0] * len(nums)
            
        product = 1
        for i in nums:
            if i !=0 :
                product *= i

        for num in nums:
            if num != 0 and have_zero:
                result.append(0)
            elif num != 0 and not have_zero:
                result.append(product//num)
            else:
                result.append(product)
        return result