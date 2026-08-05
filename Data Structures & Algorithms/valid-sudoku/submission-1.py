class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        columnDict = defaultdict(set)
        rowDict = defaultdict(set)
        squareDict = defaultdict(set)

        for r in range(9):
            for c in range(9):

                cell = board[r][c]

                if cell == '.':
                    continue

                if cell in columnDict[c] or cell in rowDict[r] or cell in squareDict[(r//3, c//3)]:
                    return False
        

                rowDict[r].add(cell)
                columnDict[c].add(cell)
                squareDict[(r//3, c//3)].add(cell)

        return True
        
        