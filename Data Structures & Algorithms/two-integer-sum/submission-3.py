class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # This stores the number as the key, and its index as the value
        diff = {} 

        for i, num in enumerate(nums):
            diffn = target - num
            
            if diffn in diff:
                # Return the index of the previously seen difference, and the current index
                return [diff[diffn], i]
                
            # Add the current number and its index to the dictionary
            diff[num] = i