import pygame
from src.game import Game
from src.config import *



class Application:
    def __init__(self):

        pygame.init()
        pygame.display.set_caption(WINDOW_TITLE)

        self.__game = None
        self.__current_screen = None
        self.__window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.__clock = pygame.time.Clock()
        self.__running = True


    def run(self) -> None:

        while self.__running:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.__running = False
                    break

            if not self.__running:
                break

            self.__window.fill((0, 0, 0))


            pygame.display.flip()


            self.__clock.tick(FPS)

        pygame.quit()


