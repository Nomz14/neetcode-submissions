class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        l, r = 1, len(numbers)
        
        while l - 1 < r - 1:
            if l - 1 < r -1 and numbers[l-1] + numbers[r-1] < target:
                l += 1
            elif l-1 < r-1 and numbers[l-1] + numbers[r-1] > target:
                r -= 1
            else:
                return [l, r]