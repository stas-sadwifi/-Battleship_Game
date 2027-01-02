import pygame
from src.ui.components.button import Button

class MainMenuScreen:
    def __init__(self) -> None:
        self.__title = "Морський Бій"
        self.__title_font = pygame.font.Font(None, 64)
        self.__button = Button(450, 350, 70, 300, "Грати", (0,0,255))



    def draw(self, surface: pygame.Surface) -> None:

        surface.fill((0,100,255))

        surf = self.__title_font.render(self.__title, True, (255,255,255))

        rect = surf.get_rect(center=(600, 200))

        surface.blit(surf, rect)

        self.__button.draw(surface)


    @property
    def button(self) -> Button:
        return self.__button