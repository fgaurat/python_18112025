from functools import wraps

def singleton_herit(cls):
    instances = {}

    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls.__new__(cls)
            cls.__init__(instances[cls], *args, **kwargs)
        else:
            instances[cls].__init__(*args, **kwargs)
        return instances[cls]

    cls.__new__orig__ = cls.__new__
    cls.__new__ = lambda c, *a, **kw: get_instance(*a, **kw)

    return cls

def singleton(cls):
    
    instances = None
    @wraps(cls)
    def wrapper(*args,**kwargs):
        nonlocal instances
        if instances is None:
            instances = cls(*args,**kwargs)
        else:
            instances.__init__(*args,**kwargs)
            
        return instances

    return wrapper

@singleton
class RectangleSingletonDeco:
    __slots__ = "__longueur","__largeur"
    __cpt = 0
    
    def __init__(self, longueur, largeur):
        self.__longueur = longueur
        self.__largeur = largeur
        RectangleSingletonDeco.__cpt +=1
    
    @classmethod
    def buildFromStr(cls,value):
        values = [int(i) for i in value.split(";")]# ["5","6"]
        # values = [5,6]
        return cls(*values)
    
    @staticmethod
    def get_cpt():
        return RectangleSingletonDeco.__cpt
    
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
        if not isinstance(o,RectangleSingletonDeco):
            return False
        return self.__longueur == o.__longueur and self.__largeur == o.__largeur

    def __str__(self) -> str:
        return f"{__class__.__name__} {self.__longueur=},{self.__largeur=}"





class CarreSingletonDeco(RectangleSingletonDeco):

    def __init__(self, cote=1):
        super().__init__(cote, cote)
        self.__cote = cote

    @property
    def cote(self):
        return self.__cote

    @cote.setter
    def cote(self,cote):
        self.__cote = cote
        self.longueur = cote
        self.largeur = cote

    def __str__(self):
        s = super().__str__()        
        return f"{__class__.__name__}({self.__cote}),{s}"
        
        
        