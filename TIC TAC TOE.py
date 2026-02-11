import tkinter as tk
from tkinter import font

"""A tic-tac-toe game build by Julia Moyo using python and Tkinter"""

class Board(tk.TK):
    def __init__(self):
        super().__init__()
        self.title("Tic-Tac-Toe")
        self._cells = {}