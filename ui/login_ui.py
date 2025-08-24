class Point:
    def __init__(self, x=0, y=0):
        if not isinstance(x, int) or not isinstance(y, int):
            raise TypeError("x et y doivent etre des nombres entiers")
        self.x = x
        self.y = y

    def get_x(self):
        return self.x

    def get_y(self):
        return self.y

    def set_x(self, x):
        if not isinstance(x, int):
            raise TypeError("x doit etre un entier.")
        self.x = x

    def set_y(self, y):
        if not isinstance(y, int):
            raise TypeError("y doit etre un entier.")
        self.y = y

    def __str__(self):
            return f"Point({self.x}, {self.y})"

    def __add__(self, autre_point):
        if not isinstance(autre_point, Point):
            raise TypeError("L'argument doit etre un objet de type Point.")
        return Point(self.x + autre_point.x, self.y + autre_point.y)


    def __mul__(self, autre_point):
        if not isinstance(autre_point, Point):
            raise TypeError("L'argument doit etre un objet de type Point.")
        return self.x == autre_point.x and self.y == autre_point.y

    class Rectangle(Point):
        def __init__(self, x, y, longueur, largeur):
            super().__init__(x, y)  # Appel du constructeur de Point
            if not isinstance(longueur, int) or not isinstance(largeur, int):
                raise TypeError("La longueur et la largeur doivent être des entiers.")
            self.longueur = longueur
            self.largeur = largeur

        def __str__(self):
            return f"Rectangle(origine={super().__str__()}, longueur={self.longueur}, largeur={self.largeur})"

        def aire(self):
            return self.longueur * self.largeur

        def perimetre(self):
            return 2 * (self.longueur + self.largeur)
