class ImmutableClass:
    def __init__(self, x, y):
        self.__x = x
        self.__y = y

    @property
    def x(self):
        return self.__x

    @property
    def y(self):
        return self.__y

    def __str__(self):
        return f"({self.__x}, {self.__y})"

    def __repr__(self):
        return f"ImmutableClass({self.__x}, {self.__y})"

    def __eq__(self, other):
        if isinstance(other, ImmutableClass):
            return self.__x == other.__x and self.__y == other.__y
        return False

    def __hash__(self):
        return hash((self.__x, self.__y))

class ImmutablePoint(ImmutableClass):
    def __init__(self, x, y):
        super().__init__(x, y)

    def distance(self, other):
        if isinstance(other, ImmutablePoint):
            return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5
        return None

class ImmutableRectangle:
    def __init__(self, x, y, width, height):
        self.__point = ImmutablePoint(x, y)
        self.__width = width
        self.__height = height

    @property
    def point(self):
        return self.__point

    @property
    def width(self):
        return self.__width

    @property
    def height(self):
        return self.__height

    def __str__(self):
        return f"({self.__point}, {self.__width}, {self.__height})"

    def area(self):
        return self.__width * self.__height

    def perimeter(self):
        return 2 * (self.__width + self.__height)

def main():
    p1 = ImmutablePoint(1, 2)
    p2 = ImmutablePoint(4, 6)
    print(p1)
    print(p1.distance(p2))
    r1 = ImmutableRectangle(1, 2, 3, 4)
    print(r1)
    print(r1.area())
    print(r1.perimeter())

if __name__ == "__main__":
    main()