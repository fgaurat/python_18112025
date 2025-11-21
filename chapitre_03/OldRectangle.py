

class OldRectangle:

    def __init__(self, longueur, largeur):
        self.__longueur = longueur
        self.__largeur = largeur

    def get_longueur(self):
        return self.__longueur

    def get_largeur(self):
        return self.__largeur

    def set_longueur(self, longueur):
        self.__longueur = longueur

    def set_largeur(self, largeur):
        self.__largeur = largeur

    def get_surface(self):
        return self.__largeur * self.__longueur

    def __eq__(self, o) -> bool:
        if not isinstance(o,Rectangle):
            return False
        return self.__longueur == o.__longueur and self.__largeur == o.__largeur

    def __str__(self) -> str:
        return f"{__class__.__name__} {self.__longueur=},{self.__largeur=}"

    
    longueur = property(get_longueur,set_longueur,doc="propriété longueur")
    largeur = property(get_largeur,set_largeur,doc="propriété largeur")
    surface = property(get_surface,doc="propriété surface")