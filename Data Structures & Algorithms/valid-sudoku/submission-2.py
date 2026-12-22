class Solution:
    def isValidSudoku(self, board):
        seen = set()

        for i in range(9):
            for j in range(9):
                num = board[i][j]

                if num == ".":
                    continue

                row = (num, i)
                col = (j, num)
                box = (i // 3, j // 3, num)

                if row in seen or col in seen or box in seen:
                    return False

                seen.add(row)
                seen.add(col)
                seen.add(box)

        return True