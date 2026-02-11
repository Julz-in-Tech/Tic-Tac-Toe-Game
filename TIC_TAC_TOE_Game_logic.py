# import tkinter as tk
# import TIC_TAC_TOE_Board 
# from TIC_TAC_TOE_Board import Board
# from tkinter import font
# from typing import NamedTuple
# from itertools import cycle


# class Player(NamedTuple):
#     label: str
#     color: str


# class Move(NamedTuple):
#     row: int
#     col: int
#     Player: Player

#     Board_size = 3
#     Default_players = (
#         Player(label = "X", color = "red"),
#         Player(label = "O", color = "black")
#     )


# class Game_Logic:
#     def __init__(self, players=Default_Players, board_size=board_size ):
#         self._players = cycle(players)
#         self.board_size = board_size
#         self.current_player = next(self._players)

#         self.winner_combo: list[Move] = []
#         self._current_moves: list[Move] = []
#         self._has_winner = False
#         self._winning_combos = []

#         self._setup_board()

#     def Board_Set_Up(self):
#         self._current_moves = [
#             [Move(row, col) for col in range(self.board_size)]
#             for row in range(self.board_size)
#         ]
#         self._winning_combos = self.get_winning_combos()

#     def get_winning_combos():
#         rows = [
#             [(move.row, move.col) for move in row]
#             for row in self._current_moves
#         ]

#         colums = [list(col) for col in zip(*rows)]
#         first_diagonal = [row[i] for i, row in enumerate(rows)]
#         second_diagonal = [col[j] for j, col in enumerate(reversed(columns))]
#         return rows + columns + [first_diagonal, second_diagonal]
    

#     def is_valid_move(self, move):
#         """Return True if move is valid, and False otherwise."""
#         row, col = move.row, move.col
#         move_was_not_played = self._current_moves[row][col].label == ""
#         no_winner = not self._has_winner
#         return no_winner and move_was_not_played
    
#     def process_move(self, move):
#         """Process the current move and check if it's a win."""
#         row, col = move.row, move.col
#         self._current_moves[row][col] = move
#         for combo in self._winning_combos:
#             results = set(
#                 self._current_moves[n][m].label
#                 for n, m in combo
#             )
#             is_win = (len(results) == 1) and ("" not in results)
#             if is_win:
#                 self._has_winner = True
#                 self.winner_combo = combo
#                 break

#     def has_winner(self):
#         """Return True if the game has a winner, and False otherwise."""
#         return self._has_winner
    
    
#     def is_tied(self):
#         """Return True if the game is tied, and False otherwise."""
#         no_winner = not self._has_winner
#         played_moves = (
#             move.label for row in self._current_moves for move in row
#         )
#         return no_winner and all(played_moves)
    
#     def switch_player(self):
#         """Return the next player""" 
#         self.current_player = next(self._players)

#     def play(self, event):
#         """Handle a player's move."""
#         clicked_btn = event.widget
#         row, col = self._cells[clicked_btn]
#         move = Move(row, col, self._game.current_player.label)
#         if self._game.is_valid_move(move):
#             self._update_button(clicked_btn)
#             self._game.process_move(move)
#             if self._game.is_tied():
#                 self._update_display(msg="Tied game!", color="red")
#             elif self._game.has_winner():
#                 self._highlight_cells()
#                 msg = f'Player "{self._game.current_player.label}" won!'
#                 color = self._game.current_player.color
#                 self._update_display(msg, color)
#             else:
#                 self._game.toggle_player()
#                 msg = f"{self._game.current_player.label}'s turn"
#                 self._update_display(msg)