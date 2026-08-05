class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count = 0
        theSet = set()
        for num in nums:
            if num in theSet:
                return True
            theSet.add(num)


        return False
                
         