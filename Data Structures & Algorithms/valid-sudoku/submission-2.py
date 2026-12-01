class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        for j in range(9):
            row_seen = set()
            for i in range(9):
                if board[i][j] == ".":
                    continue
                if board[i][j] in row_seen:
                    return False
                row_seen.add(board[i][j])

        for i in range(9):
            col_seen = set()
            for j in range(9):
                if board[i][j] == ".":
                    continue
                if board[i][j] in col_seen:
                    return False
                col_seen.add(board[i][j])
        
        for box_r in range(0, 9, 3):
            for box_c in range(0, 9, 3):
                seen = set()
                for r in range(box_r,box_r+3):
                    for c in range(box_c,box_c+3):
                        val = board[r][c]
                        if val == ".":
                            continue
                        if val in seen:
                            return False
                        seen.add(val)
        return True