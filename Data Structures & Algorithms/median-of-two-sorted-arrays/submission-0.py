class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        #Naive approach
        
        joinedL = nums1 + nums2

        joinedL.sort()

        if len(joinedL) % 2 == 0:
            upMid = len(joinedL) // 2
            median = (joinedL[upMid] + joinedL[upMid-1]) / 2
            return median
        else:
            mid = len(joinedL) // 2
            return joinedL[mid]


    

