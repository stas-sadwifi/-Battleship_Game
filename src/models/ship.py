class Ship:
    def __init__(self, size:int):
        if type(size) is not int or not 1 <= size <= 4:
            raise ValueError("Некоректний розмір корабля")

        self.__size = size
        self.__health = size
        self.__position =  ()

    @property
    def size(self) -> int:
        return self.__size

    @property
    def position(self) -> tuple[tuple[int, int], ...]:
        return self.__position

    @property
    def health(self) -> int:
        return self.__health


    def set_position(self, *args:tuple[int, int]) -> None:

        if not self.validate_position(*args):
            raise ValueError("Сталася помилка")

        self.__position = args

    def  reset_position(self) -> None:
        if self.__health != self.__size:
            raise ValueError
        self.__position = ()

    def take_damage(self) -> None:
        if self.is_sunk():
            raise ValueError("Корабель вже знищено")

        if not self.is_placed():
            raise ValueError("Корабель ще не розміщено")


        self.__health -= 1


    def is_sunk(self) -> bool:
        if self.health == 0:
            return True
        else:
            return False


    def is_placed(self) -> bool:
        if self.__position != ():
            return True
        else:
            return False


    def validate_position(self, *args:tuple[int,int]) -> bool:

        for l in args:
            if not isinstance(l, tuple) or len(l) != 2:
                # raise ValueError("НЕ ПРАВИЛЬНІ КООРДИНАТИ")
                return False


        if self.is_placed():
            # raise ValueError("Корабель Вже Розміщено")
            return False

        if len(args) != self.__size:
            # raise ValueError("НЕ ДОСТАТНЬО КООРДИНАТ")
            return False

        if len(set(args)) !=  len(args):
            # raise ValueError ("ДУБЛІКАТ КООРДИНАТ")
            return False


        x = []
        y = []
        for k in args:
            x.append(k[0])
            y.append(k[1])

        if len(set(x)) == 1:
            y.sort()
            for j in range(len(y) - 1, 0, -1):
                if y[j] - y[j - 1] != 1:
                    # raise ValueError("НЕ ПРАВИЛЬНІ КООРДИНАТИ")
                    return False


        elif len(set(y)) == 1:
            x.sort()
            for u in range(len(x) - 1, 0, -1):
                if x[u] - x[u - 1] != 1:
                    # raise ValueError("НЕ ПРАВИЛЬНІ КООРДИНАТИ")
                    return False

        else:
            # raise ValueError("НЕ ПРАВИЛЬНІ КООРДИНАТИ")
            return False
        return True









