class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:

            mid = left + right   # the index

            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                right = mid - 1 
                nums = nums[:mid]
            else:
                left = mid + 1
                nums = nums[mid:]
        return -1
