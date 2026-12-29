class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def check_row():
            for i in range(0, 9):
                row_hash = {}
                for j in range(0,9):
                    if board[i][j] == ".":
                        continue
                    elif board[i][j] in row_hash:
                        return False
                    row_hash[board[i][j]] = 1
            return True

        def check_col():
            for i in range(0, 9):
                col_hash = {}
                for j in range(0,9):
                    if board[j][i] == ".":
                        continue
                    elif board[j][i] in col_hash:
                        return False
                    col_hash[board[j][i]] = 1
            return True

        def check_square():
            for i in range(0,9,3):
                for j in range(0,9,3):
                    box_hash = {}
                    for a in range(i, i+3, 1):
                        for b in range(j, j+3, 1):
                            if board[a][b] == ".":
                                continue
                            elif board[a][b] in box_hash:
                                return False
                            box_hash[board[a][b]] = 1
            return True

        if check_row() == False:
            return False
        if check_col() == False:
            return False
        if check_square() == False:
            return False
        return True
                    

