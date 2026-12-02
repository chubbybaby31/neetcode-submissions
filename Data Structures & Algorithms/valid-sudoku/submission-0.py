class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for r in board:
            numbers = set()
            for space in r:
                if space != '.':
                    if int(space) in numbers: 
                        return False
                    numbers.add(int(space))
        
        for c in range(9):
            numbers = set()
            for s in range(9):
                space = board[s][c]
                if space != '.':
                    if int(space) in numbers: 
                        return False
                    numbers.add(int(space))
        
        for r in range(3):
            for c in range(3):
                numbers = set()
                for sr in range(3):
                    for sc in range(3):
                        space = board[3 * r + sr][3 * c + sc]
                        if space != '.':
                            if int(space) in numbers: 
                                return False
                            numbers.add(int(space))
        return True