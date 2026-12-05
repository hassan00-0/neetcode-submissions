class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # rows
        for i in range(9):
            seen = set()
            for j in range(9):
                if board[i][j] == ".":
                    continue
                if board[i][j] in seen:
                    return False
                seen.add(board[i][j])
        # cols
        for j in range(9):
            seen = set()
            for i in range(9):
                if board[i][j] == ".":
                    continue
                if board[i][j] in seen:
                    return False
                seen.add(board[i][j])
        
        # squares
        for i in range(0,9,3):
            for j in range(0,9,3):
                seen = set()
                for p in range(i,i+3):
                    for q in range(j,j+3):
                        if board[p][q] == ".":
                            continue
                        if board[p][q] in seen:
                            return False
                        seen.add(board[p][q])
        return True