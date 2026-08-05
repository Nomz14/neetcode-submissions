class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        l = 0
        r = len(nums) - 1

        while l<r:
            mid = (l + r) // 2
            
            if nums[mid] > nums[r]:
                l = mid + 1
            elif nums[mid] < nums[r]:
                r = mid
        leftSide = nums[:l]
        rightSide = nums[l:]
        pivot = l

        if target >= rightSide[0] and target <= rightSide[-1]:
            l = 0
            r = len(rightSide) - 1
            offset = pivot

            while l<=r:
                mid = (l+r)//2
                if rightSide[mid] > target:
                    r = mid - 1
                elif rightSide[mid] < target:
                    l = mid + 1
                else:
                    return mid + offset
        else:
            l = 0
            r = len(leftSide) - 1

            while l<=r:
                mid = (l+r)//2
                if leftSide[mid] > target:
                    r = mid - 1
                elif leftSide[mid] < target:
                    l = mid + 1
                else:
                    return mid
        return -1