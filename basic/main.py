grid_1 = [
    ["X", "X", "X"],
    ["O", "O", "X"],
    ["O", "X", "O"]
]

grid_2 = [
    ["X", "O", "X"],
    ["X", "O", "O"],
    ["O", "O", "X"]
]

grid_3 = [
    ["X", "O", "O"],
    ["O", "X", "X"],
    ["O", "X", "X"]
]

grid_4 = [
    ["X", "O", "X"],
    ["X", "O", "O"],
    ["O", "X", "X"]
]
# Tic-Tac-Toe Basic

def display_grid(grid: list) -> None:
    """Display a 3x3 Tic-Tac-Toe grid.

    :param grid: A 3x3 Tic-Tac-Toe board.
    :return: None
    """
    for row in range(len(grid)):
        for column in range(len(grid[row])):
            if grid[row][column] == "-" or grid[row][column] == "":
                print("   ", end="")
            else:
                print(" " + grid[row][column] + " ", end="")

            if column < len(grid[row]) - 1:
                print("|", end="")
        print()

        if row < len(grid) - 1:
            print("---+---+---")
    return None


def determine_winner(grid: list) -> str:
    """Determine whether X won, O won, there is a tie, or play continues.

    :param grid: A 3x3 Tic-Tac-Toe board.
    :return: "X", "O", "Tie", or "No winner".
    """
    for row in range(3):
        if grid[row][0] == grid[row][1] and grid[row][1] == grid[row][2]:
            if grid[row][0] == "X" or grid[row][0] == "O":
                return grid[row][0]

    for column in range(3):
        if grid[0][column] == grid[1][column] and grid[1][column] == grid[2][column]:
            if grid[0][column] == "X" or grid[0][column] == "O":
                return grid[0][column]

    if grid[0][0] == grid[1][1] and grid[1][1] == grid[2][2]:
        if grid[0][0] == "X" or grid[0][0] == "O":
            return grid[0][0]

    if grid[0][2] == grid[1][1] and grid[1][1] == grid[2][0]:
        if grid[0][2] == "X" or grid[0][2] == "O":
            return grid[0][2]

    for row in range(3):
        for column in range(3):
            if grid[row][column] == "-" or grid[row][column] == "":
                return "No winner"

    return "Tie"


grid_1 = [
    ["X", "X", "X"],
    ["O", "O", "X"],
    ["O", "X", "O"],
]

grid_2 = [
    ["O", "X", "X"],
    ["O", "X", "O"],
    ["O", "X", "O"],
]

grid_3 = [
    ["X", "O", "X"],
    ["O", "X", "O"],
    ["O", "X", "X"],
]

grid_4 = [
    ["X", "O", "X"],
    ["O", "O", "X"],
    ["X", "X", "O"],
]

grid_5 = [
    ["X", "O", "O"],
    ["X", "O", "X"],
    ["O", "X", "X"],
]


def main():
    print("Board 1")
    display_grid(grid_1)
    print("Winner:", determine_winner(grid_1))

    print("\nBoard 2")
    display_grid(grid_2)
    print("Winner:", determine_winner(grid_2))

    print("\nBoard 3")
    display_grid(grid_3)
    print("Winner:", determine_winner(grid_3))

    print("\nBoard 4")
    display_grid(grid_4)
    print("Winner:", determine_winner(grid_4))

    print("\nBoard 5")
    display_grid(grid_5)
    print("Winner:", determine_winner(grid_5))


if __name__ == "__main__":
    main()