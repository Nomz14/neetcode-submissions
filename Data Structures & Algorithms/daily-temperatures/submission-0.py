class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        stack = []  #This will take both the index and the temperature

        result = [0] * len(temperatures) #Takes in the difference in index.

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                stackT, stackInd = stack.pop()
                result[stackInd] = i - stackInd
            stack.append((t, i))
        return result
        
        




        