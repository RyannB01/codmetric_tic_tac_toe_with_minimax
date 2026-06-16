import tkinter as tk
from tkinter import messagebox
import math

# -----------------------------
# Minimax Functions
# -----------------------------

def check_winner(board):
    # Rows
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != "":
            return row[0]

    # Columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != "":
            return board[0][col]

    # Diagonals
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != "":
        return board[0][0]

    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != "":
        return board[0][2]

    return None


def is_draw(board):
    for row in board:
        if "" in row:
            return False
    return check_winner(board) is None


def minimax(board, is_maximizing):

    winner = check_winner(board)

    if winner == "O":
        return 1
    elif winner == "X":
        return -1
    elif is_draw(board):
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(3):
            for j in range(3):
                if board[i][j] == "":
                    board[i][j] = "O"
                    score = minimax(board, False)
                    board[i][j] = ""
                    best_score = max(best_score, score)

        return best_score

    else:
        best_score = math.inf

        for i in range(3):
            for j in range(3):
                if board[i][j] == "":
                    board[i][j] = "X"
                    score = minimax(board, True)
                    board[i][j] = ""
                    best_score = min(best_score, score)

        return best_score


def best_move(board):

    best_score = -math.inf
    move = None

    for i in range(3):
        for j in range(3):
            if board[i][j] == "":
                board[i][j] = "O"

                score = minimax(board, False)

                board[i][j] = ""

                if score > best_score:
                    best_score = score
                    move = (i, j)

    return move


# -----------------------------
# GUI Functions
# -----------------------------

def button_click(row, col):

    if board[row][col] != "":
        return

    board[row][col] = "X"
    buttons[row][col]["text"] = "X"

    winner = check_winner(board)

    if winner:
        messagebox.showinfo("Game Over", "You Win!")
        reset_game()
        return

    if is_draw(board):
        messagebox.showinfo("Game Over", "It's a Draw!")
        reset_game()
        return

    computer_move()


def computer_move():

    move = best_move(board)

    if move:
        r, c = move
        board[r][c] = "O"
        buttons[r][c]["text"] = "O"

    winner = check_winner(board)

    if winner == "O":
        messagebox.showinfo("Game Over", "Computer Wins!")
        reset_game()
        return

    if is_draw(board):
        messagebox.showinfo("Game Over", "It's a Draw!")
        reset_game()


def reset_game():

    global board

    board = [["" for _ in range(3)] for _ in range(3)]

    for i in range(3):
        for j in range(3):
            buttons[i][j]["text"] = ""


# -----------------------------
# Main Window
# -----------------------------

root = tk.Tk()
root.title("Tic Tac Toe - Minimax AI")
root.geometry("400x450")

title = tk.Label(
    root,
    text="Tic Tac Toe with Minimax",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

board = [["" for _ in range(3)] for _ in range(3)]
buttons = []

for i in range(3):

    row_buttons = []

    for j in range(3):

        btn = tk.Button(
            frame,
            text="",
            font=("Arial", 24, "bold"),
            width=5,
            height=2,
            command=lambda r=i, c=j: button_click(r, c)
        )

        btn.grid(row=i, column=j, padx=5, pady=5)

        row_buttons.append(btn)

    buttons.append(row_buttons)

reset_btn = tk.Button(
    root,
    text="New Game",
    font=("Arial", 12, "bold"),
    command=reset_game
)

reset_btn.pack(pady=15)

root.mainloop()