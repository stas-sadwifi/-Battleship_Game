from src.models.Bot import Bot
from src.config import *
from src.models.player import Player

class Game:
    def __init__(self):
        self.__player = Player(self)
        self.__bot = Bot(self)
        self.__game_status = PLACEMENT
        self.__current_turn = None
        self.__winner = None


    @property
    def current_turn(self):
        return self.__current_turn

    @property
    def game_status(self):
        return self.__game_status

    @property
    def winner(self):
        return self.__winner

    @property
    def player(self) -> Player:
        return self.__player

    @property
    def bot(self) -> Bot:
        return self.__bot


    def battle_start(self) -> None:
        if self.__game_status != PLACEMENT:
            raise ValueError("сталася помилка")

        if not self.__player.is_fleet_ready():
            raise ValueError("не всі кораблі розставленні")

        self.__bot.initiate_ship_auto_placement()

        if not self.__bot.is_fleet_ready():
            raise ValueError("сталась помилка спробуйте знову")

        self.__game_status = BATTLE
        self.__current_turn = self.__player


    def turn(self, member: Player | Bot, position: tuple[int, int]) -> None:

        if member is not self.__player and member is not self.__bot:
            raise ValueError("Невідомий учасник гри")

        if member != self.__current_turn:
            raise ValueError("Зараз хід іншого учасника")

        if self.game_status != BATTLE:
            raise ValueError

        if member is self.__player:
            opponent = self.__bot
        else:
            opponent = self.__player

        result = opponent.receive_shot(position)

        if opponent.is_fleet_destroyed():
            self.__winner = member
            self.__game_status = FINISHED
            self.__current_turn = None
            return


        if result == SHOTT_MISS:
            self.__current_turn = opponent



    def surrender(self) -> None:
        if self.__game_status != BATTLE:
            raise ValueError

        self.__winner = self.__bot
        self.__game_status = FINISHED
        self.__current_turn = None


    def bot_move(self) -> None:
        if self.__game_status != BATTLE:
            raise ValueError

        if self.__current_turn != self.__bot:
            raise ValueError

        res = self.__player.get_available_shots()
        self.__bot.initiate_shot(res)


