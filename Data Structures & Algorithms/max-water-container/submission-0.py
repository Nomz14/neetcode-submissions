class Solution:
    def maxArea(self, heights: List[int]) -> int:

        bigW = 0
        
        for i in range(len(heights)):
            for j in range(i+1, len(heights)):
                current = (j-i) * min(heights[i], heights[j])

                bigW = max(current, bigW)
        
        return bigW


                

