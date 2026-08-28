class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Check Row and Column
        for i in range(9):
            row = set()
            for j in range(9):
                if board[i][j] != '.':
                    if int(board[i][j]) in row:
                        return False
                    row.add(int(board[i][j]))
            col = set()
            for j in range(9):
                if board[j][i] != '.':
                    if int(board[j][i]) in col:
                        return False
                    col.add(int(board[j][i]))
        
        hashmap = {}
        # Check 3x3 sub-squares
        for row in range(9):
            for col in range(9):
                sq_index = (row // 3) * 3 + (col // 3)
                if sq_index not in hashmap:
                    hashmap[sq_index] = set()
                if board[row][col] != '.':
                    if int(board[row][col]) in hashmap[sq_index]:
                        return False
                    hashmap[sq_index].add(int(board[row][col]))

        return True