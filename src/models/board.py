import random

from models import ship
from src.config import FLEET, BOARD_SIZE, EMPTY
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


    def can_place_ship(self,ship:Ship,*args) -> bool:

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



    def place_ship(self, ship:Ship, *args):

        if not self.can_place_ship(ship, *args):
            raise ValueError("ТУТ НЕ МОЖНА РОЗМІЩАТИ КОРАБЕЛЬ")

        ship.set_position(*args)

        for i in args:
            self.__board[i[0]][i[1]] = 1



    def get_unplaced_ships(self) -> tuple[Ship, ...]:

        res = tuple((i for i in self.__ships if not i.is_placed()))
        return res



    # def generate_positions(self, ship: Ship) -> tuple[tuple[int, int], ...]:
    #
    #     direction = random.choice(("horizontal", "vertical"))
    #
    #     row = random.randint(0, BOARD_SIZE - 1)
    #     col = random.randint(0, BOARD_SIZE - 1)
    #
    #     size = ship.size
    #     total_cords = []
    #
    #     for i in range(size):
    #         x = row
    #         y = col
    #         if direction == "horizontal":
    #             y += i
    #         else:
    #             x += i
    #
    #         total_cords.append((x,y))
    #
    #     total_cords = tuple(total_cords)
    #
    #
    #     return total_cords


    def get_valid_cords(self, ship:Ship) -> list[tuple[tuple[int,int], ...]]:
        size = ship.size

        if size == 1:
            direction = ("horizontal",)
        else:
            direction = ("horizontal", "vertical")


        total_cords = []

        for d in direction:
            direction = d
            for r in range(BOARD_SIZE):
                for c in range(BOARD_SIZE):
                    cords_comb = []

                    for i in range(size):

                        if direction == "horizontal":
                            row = r
                            col = c + i
                        else:
                            row = r + i
                            col = c

                        cords_comb.append((row, col))

                    if not self.can_place_ship(ship, *cords_comb):
                        continue

                    total_cords.append(tuple(cords_comb))

        return total_cords




    def auto_place_ships(self) -> None:
        for i in self.__board:
            for j in i:
                if j != EMPTY:
                    raise ValueError("У ВАС ВЖЕ Є РОЗМІЩЕНІ КОРАБЛІ")


        ships = sorted(self.get_unplaced_ships() , key = lambda ship: ship.size, reverse=True)



        for i in range(1,11):
            for k in ships:
                pos = self.get_valid_cords(k)

                if len(pos) != 0:
                    cord = random.choice(pos)
                else:
                    #очистити дошку
                    raise NotImplementedError


                self.place_ship(k, *cord)

            else:
                return

        raise RuntimeError




        




