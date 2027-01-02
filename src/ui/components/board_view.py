import pygame
from src.config import EMPTY, SHIP, MISS, HIT, BOARD_SIZE


class BoardView:
    def __init__(self, x: int, y: int, cell_size: int) -> None:
        self.__x = x
        self.__y = y
        self.__cell_size = cell_size
        self.__colors = {
            EMPTY : (70, 130, 180),
            SHIP: (128, 128, 128),
            MISS: (255, 255, 255),
            HIT: (255, 0, 0)
        }

    def draw(self, surface: pygame.Surface,board: list[list[int]]) -> None:

        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                color = self.__colors[board[r][c]]

                x = self.__x + c * self.__cell_size
                y = self.__y + r * self.__cell_size

                rect = pygame.Rect(x, y, self.__cell_size, self.__cell_size)

                pygame.draw.rect(surface, color, rect)
                pygame.draw.rect(surface, (0, 0, 0), rect, 1)



    def get_cell(self, position: tuple[int, int]) -> tuple[int, int] | None:

        x, y = position

        col = (x - self.__x) // self.__cell_size
        row = (y - self.__y) // self.__cell_size

        if (row >= BOARD_SIZE or row < 0) or  (col >= BOARD_SIZE or col < 0) :
            return None

        return (row, col)



    def draw_highlight(self, surface: pygame.Surface, positions: tuple[tuple[int, int], ...], is_valid: bool) -> None:

        if is_valid:
            color = (0, 255, 0)
        else:
            color = (255, 0, 0)

        for i, j in positions:
            if not (0 <= i < BOARD_SIZE and 0 <= j < BOARD_SIZE):
                continue

            x = self.__x + j * self.__cell_size
            y = self.__y + i * self.__cell_size


            rect = pygame.Rect(x, y, self.__cell_size, self.__cell_size)

            pygame.draw.rect(surface, color, rect)
            pygame.draw.rect(surface, (0, 0, 0), rect, 1)






