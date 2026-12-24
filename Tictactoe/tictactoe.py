from collections import deque
from enum import Enum, auto


class PieceType(Enum):
    X = "X"
    O = "O"


class GameStatus(Enum):
    DRAW = auto()
    WIN = auto()


class PlayingPiece:
    def __init__(self, piece_type: PieceType):
        self.piece_type = piece_type


class PlayingPieceX(PlayingPiece):
    def __init__(self):
        super().__init__(PieceType.X)


class PlayingPieceO(PlayingPiece):
    def __init__(self):
        super().__init__(PieceType.O)


class Player:
    def __init__(self, name: str, playing_piece: PlayingPiece):
        self.name = name
        self.playing_piece = playing_piece


class Board:
    def __init__(self, size: int):
        self.size = size
        self.board = [
            [None] * size for _ in range(size)
        ]

    def add_piece(self, row, column, playing_piece):
        if not (0 <= row < self.size and
                0 <= column < self.size):
            return False

        if self.board[row][column] is not None:
            return False

        self.board[row][column] = playing_piece
        return True

    def get_free_cells(self):
        free_cells = []

        for i in range(self.size):
            for j in range(self.size):
                if self.board[i][j] is None:
                    free_cells.append((i, j))

        return free_cells

    def print_board(self):
        for i in range(self.size):
            for j in range(self.size):
                if self.board[i][j] is not None:
                    print(
                        self.board[i][j].piece_type.value,
                        end="   "
                    )
                else:
                    print("    ", end="")

                print(" | ", end="")

            print()


class TicTacToeGame:
    def __init__(self):
        self.players = deque()
        self.game_board = None
        self.winner = None

    def initialize_game(self):

        # Create Player 1
        cross_piece = PlayingPieceX()
        player1 = Player("Player1", cross_piece)

        # Create Player 2
        noughts_piece = PlayingPieceO()
        player2 = Player("Player2", noughts_piece)

        # Add players to queue
        self.players = deque([player1, player2])

        # Initialize board
        self.game_board = Board(3)
        self.winner = None

    def start_game(self):

        while True:

            # Remove current player from queue
            current_player = self.players.popleft()

            # Print board
            self.game_board.print_board()

            # Check available cells
            free_spaces = self.game_board.get_free_cells()

            if not free_spaces:
                return GameStatus.DRAW

            # Take user input
            try:
                user_input = input(
                    f"Player: {current_player.name} "
                    "Enter [row,column]: "
                )

                row, column = map(int, user_input.split(","))

            except ValueError:
                print("Invalid input, try again!")
                self.players.appendleft(current_player)
                continue

            # Place the piece
            valid_move = self.game_board.add_piece(
                row,
                column,
                current_player.playing_piece
            )

            if not valid_move:
                print("Incorrect position chosen, try again!")

                self.players.appendleft(current_player)
                continue

            # Add player to the end of queue
            self.players.append(current_player)

            # Check winner
            is_winner = self.check_for_winner(
                row,
                column,
                current_player.playing_piece.piece_type
            )

            if is_winner:
                self.game_board.print_board()
                self.winner = current_player
                return GameStatus.WIN

    def check_for_winner(self, row, column, piece_type):

        row_match = True
        column_match = True
        diagonal_match = True
        anti_diagonal_match = True

        board = self.game_board.board
        size = self.game_board.size

        # Check Row
        for i in range(size):
            if (
                board[row][i] is None or
                board[row][i].piece_type != piece_type
            ):
                row_match = False
                break

        # Check Column
        for i in range(size):
            if (
                board[i][column] is None or
                board[i][column].piece_type != piece_type
            ):
                column_match = False
                break

        # Check Main Diagonal
        for i in range(size):
            if (
                board[i][i] is None or
                board[i][i].piece_type != piece_type
            ):
                diagonal_match = False
                break

        # Check Anti-Diagonal
        for i in range(size):
            j = size - 1 - i

            if (
                board[i][j] is None or
                board[i][j].piece_type != piece_type
            ):
                anti_diagonal_match = False
                break

        return (
            row_match or
            column_match or
            diagonal_match or
            anti_diagonal_match
        )


if __name__ == "__main__":

    print("\n===>>> TicTacToe Game\n")

    game = TicTacToeGame()

    game.initialize_game()

    status = game.start_game()

    print("\n===>>> GAME OVER:")

    if status == GameStatus.WIN:
        print(f"{game.winner.name} won the game")

    elif status == GameStatus.DRAW:
        print("It's a Draw!")

    else:
        print("Game Ends")