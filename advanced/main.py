# Tic-Tac-Toe Advanced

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


def get_coordinate(player: str, coordinate_type: str) -> int:
    """Get a valid row or column from the player.

    :param player: The symbol for the current player.
    :param coordinate_type: Whether the coordinate is a row or column.
    :return: A coordinate from 0 to 2.
    """
    while True:
        try:
            coordinate = int(input("Player " + player + ", enter " + coordinate_type + " (0-2): "))
            if 0 <= coordinate <= 2:
                return coordinate
            print("That coordinate is outside 0-2.")
        except ValueError:
            print("Please enter a whole number.")


def main():
    grid = [
        ["", "", ""],
        ["", "", ""],
        ["", "", ""],
    ]
    player = "X"

    print("Tic-Tac-Toe")
    print("Player X goes first.")
    print("Coordinates range from 0 to 2.")
    display_grid(grid)

    while True:
        row = get_coordinate(player, "row")
        column = get_coordinate(player, "column")

        if grid[row][column] != "":
            print("That space is already occupied. Choose another.")
            continue

        grid[row][column] = player
        display_grid(grid)

        result = determine_winner(grid)
        if result == "X" or result == "O":
            print("Winner:", result)
            break
        if result == "Tie":
            print("Winner: Tie")
            break

        if player == "X":
            player = "O"
        else:
            player = "X"


if __name__ == "__main__":
    main()