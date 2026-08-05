class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        res = [1] * len(nums)

        
        prefix = 1 # represents the total product of numbers before the index.
        for num in range(len(nums)):
            res[num] = prefix
            prefix *= nums[num]
            
        suffix = 1 #represents the total product of numbers after the index.

        for num in range(len(nums)-1, -1, -1): #Going backwards
            res[num] *= suffix
            suffix *= nums[num]

        return res

            



        
        