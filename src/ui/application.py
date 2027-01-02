import pygame
from src.game import Game
from src.config import *
from src.ui.screens.main_menu_screen import MainMenuScreen


class Application:
    def __init__(self):

        pygame.init()
        pygame.display.set_caption(WINDOW_TITLE)

        self.__game = None
        self.__current_screen = None
        self.__window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.__clock = pygame.time.Clock()
        self.__running = True


        self.show_main_menu()

    def run(self) -> None:

        while self.__running:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.__running = False
                    break

                if isinstance(self.__current_screen, MainMenuScreen):
                    button = self.__current_screen.button

                    if button.is_clicked(event):
                        self.show_placement_screen()

            if not self.__running:
                break


            if isinstance(self.__current_screen, MainMenuScreen):
                self.__current_screen.draw(self.__window)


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






