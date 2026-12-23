from enum import Enum, auto


class PieceType(Enum):
    X = "X"
    O = "O"

class PlayingPiece:
    def __init__(self,piece_type:PieceType):
        self.piece_type = piece_type


class PlayingPieceX(PlayingPiece):
    def __init__(self):
        super().__init__(PieceType.X)



class PlayingPieceO(PlayingPiece):
    def __init__(self):
        super().__init__(PieceType.O)



#Board
class Board:
    def __int__(self, size:int):
        self.size = size
        self.board:List[List[Optional[Optional[PlayingPiece]]]] = [
            [None]*size for _ in range(size)
        ]


class Player:
    def __init__(self,name:str,playing_piece:PlayingPiece):
        self.name = name
        self.playing_piece = playing_piece

        


obj = PlayingPiece("O")
print(obj.piece_type)