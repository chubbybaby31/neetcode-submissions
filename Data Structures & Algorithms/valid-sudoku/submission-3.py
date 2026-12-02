class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        for r in range(9):
            for c in range(9):
                space = board[r][c]
                if space == '.': continue
                if space in rows[r]: 
                    return False
                if space in cols[c]: 
                    return False
                if space in boxes[3 * (r // 3) + c // 3]: 
                    return False
                rows[r].add(space)
                cols[c].add(space)
                boxes[3 * (r // 3) + c // 3].add(space)
        return True