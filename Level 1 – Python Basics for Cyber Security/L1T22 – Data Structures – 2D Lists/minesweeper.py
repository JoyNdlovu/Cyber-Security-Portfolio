# Task 22

def count_adjacent_mines(grid, row, col):
    """This function is for counting mines around a specific cell"""

    # Check directions adjacent to grid (horizontal, vertical, diagonal)
    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),          (0, 1),
        (1, -1), (1, 0), (1, 1)
    ]

    count = 0  

    # Loop through each direction in the grid.
    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        # Checks for new position inside the grid (avoid out of bounds)
        if 0 <= new_row < len(grid) and 0 <= new_col < len(grid[0]):
            # Check if the grid is a mine (#)
            if grid[new_row][new_col] == "#":
                count += 1  # Increment a mine.

    return count

def minesweeper(grid):
    """This function is for converting the grid into mine counts"""

    # Store the results.
    result = []

    # Loop through each row
    for row in range(len(grid)):
        new_row = []  # New row for results.

        # Loop through each column
        for col in range(len(grid[0])):

            # If cell is a mine, keep it as "#"
            if grid[row][col] == "#":
                new_row.append("#")
            else:
                # else, calculate number of adjacent mines
                mines_count = count_adjacent_mines(grid, row, col)
                new_row.append(mines_count)

        # Add the completed row to the result grid
        result.append(new_row)

    return result


# Example of an input. 
grid = [
    ["-", "-", "-", "#", "#"],
    ["-", "#", "-", "-", "-"],
    ["-", "-", "#", "-", "-"],
    ["-", "#", "#", "-", "-"],
    ["-", "-", "-", "-", "-"]
]

# Call function and print the result
output = minesweeper(grid)

for row in output:
    print(row)