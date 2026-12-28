from src.models.board import Board
import random

class Bot:
    def __init__(self, game):
        self.__game = game
        self.__board = Board()


    def initiate_ship_auto_placement(self) -> None:
        self.__board.auto_place_ships()


    def get_board(self) -> list[list[int]]:
        return self.__board.get_board()



    def is_fleet_ready(self) -> bool:
        return self.__board.is_fleet_ready()


    def is_fleet_destroyed(self) -> bool:
        return self.__board.is_fleet_destroyed()


    def receive_shot(self, position: tuple[int, int]) -> str:
        return self.__board.hit(position)


    def initiate_shot(self, cords: list[tuple[int, int]]) -> None:
        cord = random.choice(cords)
        self.__game.turn(self, cord)