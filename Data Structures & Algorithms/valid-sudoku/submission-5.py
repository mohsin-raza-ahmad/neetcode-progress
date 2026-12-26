class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowmap = defaultdict(set)
        colmap = defaultdict(set)
        gridmap = defaultdict(set)
        for row in range(len(board)):
            for col in range(len(board)):
                if board[row][col] == ".":
                    continue
                elif (board[row][col] in rowmap[row] or board[row][col] in colmap[col] or board[row][col] in gridmap[(row//3, col//3)]):
                    return False
                else:
                    rowmap[row].add(board[row][col])
                    colmap[col].add(board[row][col])
                    gridmap[(row//3, col//3)].add(board[row][col])
        return True