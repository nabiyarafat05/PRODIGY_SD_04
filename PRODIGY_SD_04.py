def print_grid(grid):
    for row in grid:
        print(" ".join(str(num) if num != 0 else "." for num in row))


def is_safe(grid, row, col, num):
    # check row
    if num in grid[row]:
        return False

    # check column
    for i in range(9):
        if grid[i][col] == num:
            return False

    # check 3x3 subgrid
    start_row, start_col = row - row % 3, col - col % 3
    for i in range(3):
        for j in range(3):
            if grid[start_row + i][start_col + j] == num:
                return False

    return True


def solve_sudoku(grid):
    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:  # empty cell
                for num in range(1, 10):
                    if is_safe(grid, row, col, num):
                        grid[row][col] = num
                        if solve_sudoku(grid):
                            return True
                        grid[row][col] = 0  # backtrack
                return False
    return True


# ---- Main Program ----
print("Enter the Sudoku puzzle row by row (use 0 for empty cells):")
sudoku_grid = []
for i in range(9):
    row = list(map(int, input(f"Row {i+1}: ").split()))
    if len(row) != 9:
        print("Each row must have 9 numbers!")
        exit()
    sudoku_grid.append(row)

print("\nInput Sudoku:")
print_grid(sudoku_grid)

if solve_sudoku(sudoku_grid):
    print("\nSolved Sudoku:")
    print_grid(sudoku_grid)
else:
    print("\nNo solution exists.")