class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        
        A, B = nums1, nums2
        total = len(A) + len(B)
        half = (len(A) + len(B)) // 2

        if len(A) > len(B):
            B, A = A, B
        l, r = 0, len(A) - 1
        while True:
            i = (l + r) // 2
            j = half - i - 2 #This to count the offset as lists are 0 indexed

            ALeft = A[i] if i>=0 else float("-inf")
            #The last element of the left side of the portion in the first list ^
            ARight = A[i+1] if (i + 1) < len(A) else float("inf")
            #The first element of the right side of the portion in the first list ^
            BLeft = B[j] if j >= 0 else float("-inf")
            #The last element of the left side of the portion in the second list ^
            BRight = B[j + 1] if (j + 1) < len(B) else float ("inf")
            #The first element of the right side of the portion in the second list ^

            if ALeft <= BRight and BLeft <= ARight:
                if total % 2:
                    #odd case
                    return min(ARight, BRight)
                    #even case
                return (max(ALeft, BLeft) + min(ARight, BRight)) / 2
            elif ALeft > BRight:
                r = i - 1
            else:
                l = i + 1

    

