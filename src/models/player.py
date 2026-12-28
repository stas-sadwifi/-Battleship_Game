from src.models.board import Board
from src.models.ship import Ship
from src.models.game import Game
from src.config import *

class Player:
    def __init__(self, game: Game) -> None:
        self.__board = Board()
        self.__game = game

    def initiate_ship_placement(self, ship: Ship, *args: tuple[int, int]) -> None:
        self.__board.place_ship(ship, *args)


    def check_ship_placement(self, ship: Ship, *args: tuple[int, int]) -> bool:
        return self.__board.can_place_ship(ship, *args)

    def initiate_ship_auto_placement(self) -> None:
        self.__board.auto_place_ships()

    def initiate_clear_board(self) -> None:
        self.__board.clear_board()


    def get_unplaced_ships(self) -> tuple[Ship, ...]:
        return self.__board.get_unplaced_ships()

    def get_board(self) -> list[list[int]]:
        return self.__board.get_board(hide_ships=False)

    def is_fleet_ready(self) -> bool:
        return self.__board.is_fleet_ready()


    def is_fleet_destroyed(self) -> bool:
        return self.__board.is_fleet_destroyed()



    def initiate_shot(self, position: tuple[int, int]) -> None:
        self.__game.turn(self, position)



    def receive_shot(self, position: tuple[int, int]) -> str:
        return self.__board.hit(position)



    def initiate_surrender(self) -> None:
        self.__game.surrender()


    def initiate_battle_start(self) -> None:
        self.__game.battle_start()



    def get_available_shots(self) -> list[tuple[int, int]]:
        return self.__board.get_available_shots()





