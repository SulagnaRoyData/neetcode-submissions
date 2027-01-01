class Solution:
    def isValidSudoku(self, board):
        for row in range(9):
            seen=set()

            for col in range(9):
                digit = board[row][col]

                if digit == ".":
                    continue

                if digit in seen:
                    return False

                seen.add(digit)

        for col in range(9):
            seen=set()

            for row in range(9):
                digit = board[row][col]

                if digit == ".":
                    continue

                if digit in seen:
                    return False

                seen.add(digit)

        for box_row in range(0,9,3):
            for box_col in range(0,9,3):

                seen=set()

                for row in range(box_row,box_row+3):
                    for col in range(box_col,box_col+3):

                        digit = board[row][col]

                        if digit == ".":
                            continue

                        if digit in seen:
                            return False

                        seen.add(digit)
                        
        return True

        
        




















        return True