class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #hash map which will contain the value and its respective index.
        hashMap = {}

        for i, n in enumerate(nums):
            difference = target - n #Find the difference so we can check if it has been seen in the dictionary
            if difference in hashMap:
                return [hashMap[difference], i] # returns the difference's index and the index of the current number in loop
            hashMap[n] = i
