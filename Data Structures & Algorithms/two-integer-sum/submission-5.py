class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # This stores the number as the key, and its index as the value
        ints = {} 

        for i, num in enumerate(nums):
            diffn = target - num
            
            if diffn in ints:
                # Return the index of the previously seen difference, and the current index
                return [ints[diffn],i]
                
            # Add the current number and its index to the dictionary
            ints[num] = i