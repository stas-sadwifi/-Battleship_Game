class Ship:
    def __init__(self, size:int):
        if isinstance(size, int):
            if size > 4 or size <= 0:
                raise ValueError("НЕ КОРЕКТНИЙ ВВІД")
        else:
            raise ValueError("НЕ КОРЕКТНИЙ ВВІД")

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

        for l in args:
            if not isinstance(l, tuple) or len(l) != 2:
                raise ValueError

        if self.is_placed():
            raise ValueError("Корабель Вже Розміщено")

        if len(args) != self.__size:
            raise ValueError("НЕ КОРЕКТНИЙ ВВІД")

        if len(set(args)) !=  len(args):
            raise ValueError ("НЕ КОРЕКТНИЙ ВВІД")

        x = []
        y = []
        for k in args:
            x.append(k[0])
            y.append(k[1])

        if len(set(x)) == 1:
            y.sort()
            for j in range(len(y)-1, 0, -1):
                if  y[j] - y[j-1] != 1:
                    raise ValueError


        elif len(set(y)) == 1:
            x.sort()
            for u in range(len(x) - 1, 0 ,-1):
                if x[u] -  x[u-1] != 1:
                    raise ValueError

        else:
            raise ValueError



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




a = Ship(4)
a.set_position((1,3), (2,3), (3,3), (4,3))
print(a.position)
a.take_damage()
print(a.health)
a.is_placed()

a.set_position((1,3), (2,3), (3,3), (4,3))