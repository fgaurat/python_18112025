from Rectangle import Rectangle
from Carre import Carre
from Cercle import Cercle
from DataRectangle import DataRectangle
from typing import Protocol

class SurfaceAble(Protocol):

    def surface(self):...
        

def show_surface(o:SurfaceAble):
    print(o.surface)

def main_01():
    r = Rectangle(5,6)
    # print(r._Rectangle__longueur)
    print(r.get_longueur()) # 5
    
    r.set_longueur(12)
    print(r.get_longueur()) # 12
    
    print(r.get_surface()) # 72
    
    s = str(r)
    print(s)
    
    print(50*'-')
    r = Rectangle(5,6)
    r1 = Rectangle(5,6)
    if r==r1:
        print("ok")
    else:
        print("ko")
        
    print(r1.longueur)
    r1.longueur = 25

def main_02():
    
    r = Rectangle(5,6)    
    r1 = Rectangle(5,6)    
    r2 = Rectangle.buildFromStr("5;6")    
    print(r.longueur)
    print(Rectangle.longueur.__doc__)
    r.longueur = 12
    print(r.longueur)
    
    print("Rectangle get_cpt",Rectangle.get_cpt())
    print("r get_cpt",r.get_cpt())
    
def main_03():
    d = DataRectangle(5,6)
    print(d)
    print(d.surface)

def main_04():
    r = Rectangle(5,6)
    # print(r.__dict__)
    r.longeur = 1000
    # print(r.__dict__)
    print(r.surface)

def main_05():
    c = Cercle(2)
    print(c.rayon)
    print(c.surface)

def main():
    c = Cercle(2)
    r = Rectangle(5,6)
    show_surface(c)
    show_surface(r)
    
    

if __name__=='__main__':
    main()
