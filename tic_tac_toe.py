#!/usr/bin/env python3
"""
Tic-Tac-Toe Game
A simple command-line tic-tac-toe game for two players.
"""


def create_board():
    """Create and return an empty tic-tac-toe board."""
    return [[' ' for _ in range(3)] for _ in range(3)]


def display_board(board):
    """Display the current state of the board."""
    print("\n")
    print("     1   2   3")
    print("   +---+---+---+")
    for i, row in enumerate(board, 1):
        print(f" {i} | {row[0]} | {row[1]} | {row[2]} |")
        print("   +---+---+---+")
    print()


def is_valid_move(board, row, col):
    """Check if a move is valid."""
    if row < 0 or row > 2 or col < 0 or col > 2:
        return False
    return board[row][col] == ' '


def make_move(board, row, col, player):
    """Place a player's mark on the board."""
    board[row][col] = player


def check_winner(board, player):
    """Check if the specified player has won."""
    # Check rows
    for row in board:
        if all(cell == player for cell in row):
            return True

    # Check columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True

    return False


def is_board_full(board):
    """Check if the board is full (draw condition)."""
    return all(cell != ' ' for row in board for cell in row)


def get_player_move(board, player):
    """Get a valid move from the current player."""
    while True:
        try:
            print(f"Player {player}'s turn")
            row = int(input("Enter row (1-3): ")) - 1
            col = int(input("Enter column (1-3): ")) - 1

            if is_valid_move(board, row, col):
                return row, col
            else:
                print("Invalid move! That position is already taken or out of bounds.")
                print("Please try again.")
        except (ValueError, IndexError):
            print("Invalid input! Please enter numbers between 1 and 3.")


def play_game():
    """Main game loop."""
    print("=" * 40)
    print("Welcome to Tic-Tac-Toe!")
    print("=" * 40)
    print("\nPlayer 1: X")
    print("Player 2: O")
    print("\nTo make a move, enter the row and column numbers (1-3).")

    board = create_board()
    current_player = 'X'

    while True:
        display_board(board)

        # Get player move
        row, col = get_player_move(board, current_player)
        make_move(board, row, col, current_player)

        # Check for winner
        if check_winner(board, current_player):
            display_board(board)
            print("=" * 40)
            print(f"🎉 Player {current_player} wins! 🎉")
            print("=" * 40)
            break

        # Check for draw
        if is_board_full(board):
            display_board(board)
            print("=" * 40)
            print("It's a draw!")
            print("=" * 40)
            break

        # Switch player
        current_player = 'O' if current_player == 'X' else 'X'

    # Ask to play again
    play_again = input("\nWould you like to play again? (y/n): ").lower()
    if play_again == 'y':
        play_game()
    else:
        print("\nThanks for playing! Goodbye!")


if __name__ == "__main__":
    play_game()
