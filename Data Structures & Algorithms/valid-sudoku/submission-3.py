class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for r in range(9):
            check = set()
            for c in range(9):
                if board[r][c] == '.':
                    continue
                elif board[r][c] in check:
                    return False
                else:
                    check.add(board[r][c])

        for r in range(9):
            check = set()
            for c in range(9):
                if board[c][r] == '.':
                    continue
                elif board[c][r] in check:
                    return False
                else:
                    check.add(board[c][r])

        check = {}
        for i in range(9):
            check[i] = set()
        for r in range(9):
            for c in range(9):
                index = (r // 3) * 3 + (c // 3)
                if board[r][c] == '.':
                    continue
                if board[r][c] in check[index]:
                    return False
                else:
                    check[index].add(board[r][c])
                
                
        
        return True
