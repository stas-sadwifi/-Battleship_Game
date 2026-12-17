from src.config import FLEET
from src.models.ship import Ship

class Board:
    def __init__(self):
        self.__board = [[0
            for x in range(10)
        ]for i in range(10)]

        self.__ships = self.create_fleet()


    def create_fleet(self) -> list[Ship]:
        fleet  = []

        for i,x in FLEET.items():
            for j in range(x):
                ship = Ship(i)
                fleet.append(ship)

        return fleet


    def belongs_board(self, ship:Ship) -> bool:
        for i in self.__ships:
            if ship is i:
                return True
        else:
            return False


    def can_place_ship(self,ship:Ship,*args):

        if not ship.validate_position(*args):
            return False

        if not self.belongs_board(ship):
            return False

        for y, x in args:

            if not (0 <= y < 10 and 0 <= x < 10):
                return False

            for l in range(-1, 2):
                row = y + l

                for j in range(-1, 2):
                    col = x + j

                    if 0 <= row < 10 and 0 <= col < 10:
                        if self.__board[row][col] == 1:
                            return False

        else:
            return True




