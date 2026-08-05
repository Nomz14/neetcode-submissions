class Solution:
    def maxArea(self, heights: List[int]) -> int:

        bigW = 0
        
        i = 0

        j = len(heights) - 1

        while i < j:

            current = (j-i) * min(heights[i], heights[j])
            
            bigW = max(current, bigW)

            if heights[i] < heights[j]:
                i+=1
            else:
                j-=1

        return bigW

            

                

