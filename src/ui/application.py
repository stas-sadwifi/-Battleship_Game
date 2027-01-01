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



    def show_main_menu(self) -> None:

        if self.__game is not None and self.__game.game_status == BATTLE:
            raise ValueError

        self.__current_screen = MainMenuScreen()

        self.__game = None



    def show_placement_screen(self) -> None:

        if not isinstance(self.__current_screen, MainMenuScreen):
            raise ValueError


        if self.__game is not None:
            raise ValueError

        self.__game = Game()
        self.__current_screen = PlacementScreen()



    def show_battle_screen(self) -> None:

        if not isinstance(self.__current_screen, PlacementScreen):
            raise ValueError

        if self.__game is None:
            raise ValueError


        self.__game.player.initiate_battle_start()

        self.__current_screen = BattleScreen()



    def show_result_screen(self) -> None:

        if not isinstance(self.__current_screen, BattleScreen):
            raise ValueError

        if self.__game is None:
            raise ValueError

        if self.__game.game_status != FINISHED:
            raise ValueError


        self.__current_screen = ResultScreen()






