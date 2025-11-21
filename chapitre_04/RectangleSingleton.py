

class RectangleSingleton:
    __slots__ = "__longueur","__largeur"
    __cpt = 0
    
    instance = None       # Attribut statique de classe
    
    def __new__(cls,longueur,largeur): 
        "méthode de construction standard en Python"
        if cls.instance is None:
            cls.instance = object.__new__(cls)
        return cls.instance    
    
    def __init__(self, longueur, largeur):
        self.__longueur = longueur
        self.__largeur = largeur
        RectangleSingleton.__cpt +=1
    
    @classmethod
    def buildFromStr(cls,value):
        values = [int(i) for i in value.split(";")]# ["5","6"]
        # values = [5,6]
        return cls(*values)
    
    @staticmethod
    def get_cpt():
        return RectangleSingleton.__cpt
    
    @property
    def longueur(self):
        """
        property longueur
        """
        return self.__longueur
    
    @property
    def largeur(self):
        return self.__largeur

    @longueur.setter
    def longueur(self, longueur):
        self.__longueur = longueur
    
    @largeur.setter
    def largeur(self, largeur):
        self.__largeur = largeur
    
    @property
    def surface(self):
        return self.__largeur * self.__longueur

    def __eq__(self, o) -> bool:
        if not isinstance(o,RectangleSingleton):
            return False
        return self.__longueur == o.__longueur and self.__largeur == o.__largeur

    def __str__(self) -> str:
        return f"{__class__.__name__} {self.__longueur=},{self.__largeur=}"

