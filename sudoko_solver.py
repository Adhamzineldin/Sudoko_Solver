class Suduko:
    import pyautogui as pg
    from time import sleep
    def __init__(self, array_input=True, grid=[], auto_click=True):

        if array_input:
            sudoku_grid = [
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0]

            ]
            for x in range(1, 10):
                row = (input(f'Row {x} : '))
                row = [int(n) for n in row]
                sudoku_grid[x - 1] = row
            for row in sudoku_grid:
                print(row)
            print("# ---------------------------- SOLVED ------------------------------- #")
        else:
            sudoku_grid = grid
            if len(sudoku_grid) == 0:
                sudoku_grid = [
                        [0, 0, 0, 0, 0, 0, 0, 0, 0],
                        [0, 0, 0, 0, 0, 0, 0, 0, 0],
                        [0, 0, 0, 0, 0, 0, 0, 0, 0],
                        [0, 0, 0, 0, 0, 0, 0, 0, 0],
                        [0, 0, 0, 0, 0, 0, 0, 0, 0],
                        [0, 0, 0, 0, 0, 0, 0, 0, 0],
                        [0, 0, 0, 0, 0, 0, 0, 0, 0],
                        [0, 0, 0, 0, 0, 0, 0, 0, 0],
                        [0, 0, 0, 0, 0, 0, 0, 0, 0]

                ]

        solved = self.sudoku_algorithm(puzzle=sudoku_grid)
        if solved != 'Unsolvable':
            for row in solved:
                print(row)
        else:
            print(solved)
        if auto_click:
            self.auto_put(sudoku_grid)

    def sudoku_algorithm(self, puzzle):
        # ---------------------------- To Check If I can Put A Number ------------------------------- #
        def can_put(row, col, num):
            sub_row = (row // 3) * 3
            sub_col = (col // 3) * 3
            for i in range(3):
                for j in range(3):
                    if puzzle[sub_row + i][sub_col + j] == num:
                        return False
            for i in range(9):
                if puzzle[row][i] == num:
                    return False
                if puzzle[i][col] == num:
                    return False
            return True

        # ---------------------------- Back Tracking Algorithm ------------------------------- #
        def solve():

            for row in range(9):
                for col in range(9):
                    if puzzle[row][col] == 0:
                        for num in range(1, 10):
                            if can_put(row, col, num):
                                puzzle[row][col] = num
                                if solve():
                                    return True
                                puzzle[row][col] = 0
                        return False
            return True

        if solve():
            return puzzle
        else:
            return "Unsolvable"

    def auto_put(self, grid):
        # ---------------------------- PyAutoGUI ------------------------------- #
        print('5 seconds and i will input all the number get ready!!')
        self.sleep(5)
        numbers = []
        for row in grid:
            for number in row:
                numbers.append(str(number))

        counter = []
        for number in numbers:
            self.pg.press(number)
            self.pg.hotkey('right')
            counter.append(number)
            if len(counter) % 9 == 0:
                self.pg.hotkey('down')
                for _ in range(8):
                    self.pg.hotkey('left')
