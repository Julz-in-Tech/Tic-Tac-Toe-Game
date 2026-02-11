# import tkinter as tk
# from tkinter import font
# import TIC_TAC_TOE_Board 
# from TIC_TAC_TOE_Board import Board

# """My TIC-TAC-TOE Board"""

# class Board(tk.TK):
#     def __init__(self):
#         super().__init__()
#         self.title("Tic-Tac-Toe")
#         self._cells = {}
#         self._create_board_display()
#         self._create_board_grid()

#     def create_board_frame(self):
#         frame = tk.Frame(master=self)
#         frame.pack(fill=tk.X) #using .pack() to place frame on the main window's top border
#         self.display = tk.Label(
#             master = frame,             #Creating label object
#             text= "Are you ready?",
#             font = font.Font(size=28, weight = "bold"),
#         )      
#         self.display.pack()

#     def create_board_grid(self):
#         grid_frame = tk.Frame(master=self)
#         grid_frame.pack()
#         for row in range(3):
#             self.rowconfigure(row, weight=1, minsize=50)
#             self.columnconfigure(row, weight=1, minsize=75)
#             for col in range(3):
#                 button = tk.Button(
#                     master = grid_frame,
#                     text = "",
#                     font = font.Font(size=36, weight="bold",),
#                     fg = "black",
#                     width = 3,
#                     height = 2,
#                     highlightbackground="grey",
#                 )

#             self.cells[button] = (row, col)
#             button.grid(
#                 row = row,
#                 column = col,
#                 padx = 5,
#                 pady = 5,
#                 sticky = "nsew"
#             )

#     def _update_button(self, clicked_btn):
#         clicked_btn.config(text=self._game.current_player.label)
#         clicked_btn.config(fg=self._game.current_player.color)


#     def _update_display(self, msg, color="black"):
#         self.display["text"] = msg
#         self.display["fg"] = color

    
#     def _highlight_cells(self):
#         for button, coordinates in self._cells.items():
#             if coordinates in self._game.winner_combo:
#                 button.config(highlightbackground="blue")

#     def main():
#         """Create the game's board and run its main loop."""
#         game = TicTacToeGame()
#         board = TIC_TAC_TOE_Board()
#         board.mainloop()


#         if __name__ == "__main__":
#             main()