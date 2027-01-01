from operator import pos

import pygame


class Button:
    def __init__(self, x: int, y: int, height: int, width: int, text: str, color: tuple[int, int, int],):

        self.__rect = pygame.Rect(x, y, width, height)
        self.__text = text
        self.__color = color
        self.__enable = True
        self.__font = pygame.font.Font(None, 36)
        self.__text_color = (255, 255, 255)



    def draw(self, surface: pygame.Surface) -> None:

        if not self.__enable:
            self.__text_color = (255,0,0)
        else:
            self.__text_color = self.__text_color


        pygame.draw.rect(surface, self.__color, self. __rect)

        text_surface = self.__font.render(self.__text, True, self.__text_color)

        text_rect = text_surface.get_rect(center=self.__rect.center)

        surface.blit(text_surface, text_rect)



    def is_clicked(self, event: pygame.event.Event) -> bool:

        if not self.__enable:
            return False

        if event.type != pygame.MOUSEBUTTONDOWN:
            return False

        if event.button != 1:
            return False

        return self.__rect.collidepoint(event.pos)


    def set_enable(self, enable:bool) -> None:

        self.__enable = enable




