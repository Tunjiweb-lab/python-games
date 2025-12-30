# Maze Game (ASCII) - Python 3.14.2
import os

# Define the maze (S = Start, G = Goal, # = Wall, ' ' = Path)
maze = [
    ["#", "#", "#", "#", "#", "#", "#", "#", "#", "#"],
    ["#", "S", " ", " ", "#", " ", " ", " ", "G", "#"],
    ["#", "#", "#", " ", "#", " ", "#", " ", "#", "#"],
    ["#", " ", "#", " ", " ", " ", "#", " ", " ", "#"],
    ["#", " ", "#", "#", "#", "#", "#", "#", " ", "#"],
    ["#", " ", " ", " ", " ", " ", " ", "#", " ", "#"],
    ["#", "#", "#", "#", "#", "#", " ", "#", " ", "#"],
    ["#", " ", " ", " ", " ", "#", " ", "#", " ", "#"],
    ["#", " ", "#", "#", " ", "#", " ", " ", " ", "#"],
    ["#", "#", "#", "#", "#", "#", "#", "#", "#", "#"]
]

# Find the start position
for i, row in enumerate(maze):
    for j, cell in enumerate(row):
        if cell == "S":
            player_pos = [i, j]

def print_maze():
    os.system('cls' if os.name == 'nt' else 'clear')  # Clear console
    for i, row in enumerate(maze):
        line = ""
        for j, cell in enumerate(row):
            if [i, j] == player_pos:
                line += "P"  # Player
            else:
                line += cell
        print(line)

# Game loop
while True:
    print_maze()
    move = input("Move (W/A/S/D): ").upper()

    if move not in ["W", "A", "S", "D"]:
        print("Invalid move! Use W/A/S/D.")
        continue

    # Calculate new position
    new_pos = player_pos.copy()
    if move == "W":
        new_pos[0] -= 1
    elif move == "S":
        new_pos[0] += 1
    elif move == "A":
        new_pos[1] -= 1
    elif move == "D":
        new_pos[1] += 1

    # Check walls
    if maze[new_pos[0]][new_pos[1]] != "#":
        player_pos = new_pos

    # Check goal
    if maze[player_pos[0]][player_pos[1]] == "G":
        print_maze()
        print("🎉 Congratulations! You reached the goal!")
        break
