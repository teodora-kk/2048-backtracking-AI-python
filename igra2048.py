import tkinter as tk
import random
import copy

SIZE = 4
DEPTH = 3

def init_board():
    board = [[0]*SIZE for _ in range(SIZE)]
    add_tile(board)
    add_tile(board)
    return board

def add_tile(board):
    empty = [(i, j) for i in range(SIZE) for j in range(SIZE) if board[i][j] == 0]
    if empty:
        i, j = random.choice(empty)
        board[i][j] = 2 if random.random() < 0.9 else 4

def compress(row):
    row = [x for x in row if x != 0]
    row += [0] * (SIZE - len(row))
    return row

def merge(row):
    for i in range(SIZE - 1):
        if row[i] == row[i + 1] and row[i] != 0:
            row[i] *= 2
            row[i + 1] = 0
    return row

def move_left(board):
    return [compress(merge(compress(row))) for row in board]

def move_right(board):
    return [list(reversed(row)) for row in move_left([list(reversed(row)) for row in board])]

def transpose(board):
    return [list(row) for row in zip(*board)]

def move_up(board):
    return transpose(move_left(transpose(board)))

def move_down(board):
    return transpose(move_right(transpose(board)))


#BACKTRACKING

def evaluate(board):
    empty = sum(row.count(0) for row in board)
    max_tile = max(max(row) for row in board)
    return empty * 10 + max_tile

def backtrack(board, depth):
    if depth == 0:
        return evaluate(board)

    best = -1
    for move in [move_left, move_right, move_up, move_down]:
        new = move(copy.deepcopy(board))
        if new != board:
            best = max(best, backtrack(new, depth - 1))
    return best

def best_move(board):
    moves = {
        move_left: "LEFT",
        move_right: "RIGHT",
        move_up: "UP",
        move_down: "DOWN"
    }

    best_score = -1
    best_action = None

    for move, name in moves.items():
        new = move(copy.deepcopy(board))
        if new != board:
            score = backtrack(new, DEPTH)
            if score > best_score:
                best_score = score
                best_action = move

    return best_action


class Game2048:
    def __init__(self, root):
        self.root = root
        self.root.title("2048 - Backtracking AI")

        self.board = init_board()
        self.labels = [[None]*SIZE for _ in range(SIZE)]

        for i in range(SIZE):
            for j in range(SIZE):
                lbl = tk.Label(root, text="", width=6, height=3,
                               font=("Arial", 18), borderwidth=2, relief="solid")
                lbl.grid(row=i, column=j, padx=5, pady=5)
                self.labels[i][j] = lbl

        btn = tk.Button(root, text="AI potez (Backtracking)", command=self.ai_move)
        btn.grid(row=SIZE, column=0, columnspan=SIZE, pady=10)

        self.update_gui()

    def update_gui(self):
        for i in range(SIZE):
            for j in range(SIZE):
                value = self.board[i][j]
                self.labels[i][j].config(text=str(value) if value != 0 else "")

    def ai_move(self):
        move = best_move(self.board)
        if move:
            self.board = move(self.board)
            add_tile(self.board)
            self.update_gui()


root = tk.Tk()
game = Game2048(root)
root.mainloop()
