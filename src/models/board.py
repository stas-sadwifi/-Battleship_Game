import random

from models import ship
from src.config import *
from src.models.ship import Ship

class Board:
    def __init__(self):
        self.__board = [[EMPTY
            for x in range(BOARD_SIZE)
        ]for i in range(BOARD_SIZE)]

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
                    self.clear_board()
                    break

                self.place_ship(k, *cord)

            else:
                return

        raise RuntimeError("Сталася помилка при розміщувані кораблів, спрробуйте ще раз")


    def clear_board(self) -> None:
        for i in self.__ships:
            i.reset_position()



        self.__board =[[EMPTY
            for x in range(BOARD_SIZE)
        ]for i in range(BOARD_SIZE)]




    def find_ship(self, pos: tuple[int, int]) -> Ship | None:

        for i in self.__ships:
            if pos in i.position:
                return i
        else:
            return None


    def hit(self, pos: tuple[int, int]) -> str:

        if not isinstance(pos, tuple) or len(pos) != 2:
            raise ValueError("Сталася помилка")

        if not (0 <= pos[0] < BOARD_SIZE and 0 <= pos[1] < BOARD_SIZE):
            raise ValueError("Координата не в межах дошки")

        if self.__board[pos[0]][pos[1]] == HIT or self.__board[pos[0]][pos[1]] == MISS:
            raise ValueError("Сюди стріляти не можна")


        r,c = pos
        cell = self.__board[r][c]

        match cell:
            case 0:
                self.__board[r][c] = MISS
                return SHOTT_MISS

            case 1:
                found_ship = self.find_ship(pos)

                # if found_ship is None:
                #     raise RuntimeError("Корабель не знайдено")

                found_ship.take_damage()

                self.__board[r][c] = HIT


                if found_ship.is_sunk():
                    self.mark_unavailable_cells(found_ship)
                    return SHOTT_SUNK
                else:
                    return SHOTT_HIT



    def mark_unavailable_cells(self, ship:Ship, ) -> None:
        pos = ship.position

        for y, x in pos:
            for l in range(-1, 2):
                row = y + l

                for j in range(-1, 2):
                    col = x + j

                    if 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE:
                        if self.__board[row][col] == EMPTY:
                            self.__board[row][col] = MISS



    def get_available_shots(self) -> list[tuple[int, int]]:

        available_shots = []

        for i in range(len(self.__board)):
            for j in range(len(self.__board[i])):
                if self.__board[i][j] == EMPTY or self.__board[i][j] == SHIP:
                    available_shots.append((i,j))

        return available_shots



    def is_fleet_ready(self) -> bool:

        if len(self.get_unplaced_ships()) == 0:
            return True
        else:
            return False



    def is_fleet_destroyed(self) -> bool:

        for i in self.__ships:
            if not i.is_sunk():
                return False

        else:
            return True


    def get_board(self, hide_ships: bool = True) -> list[list[int]]:

        copy_board = [k.copy() for k in self.__board]

        if hide_ships:
            for i in range(len(copy_board)):
                for j in range(len(copy_board[i])):
                    if copy_board[i][j] == SHIP:
                        copy_board[i][j] = EMPTY

        return copy_board







        




