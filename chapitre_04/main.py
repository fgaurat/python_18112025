from Rectangle import Rectangle
from RectangleSingleton import RectangleSingleton
from Test import Test
from RectangleSingletonDeco import RectangleSingletonDeco

def main():
    # t = Test()
    # t("fred")
    r = RectangleSingleton(2,3)
    r1 = RectangleSingleton(29,37)
    print(hex(id(r)))
    print(hex(id(r1)))
    r.longueur = 1000
    print(r)
    print(r1)
    print(type(r))
    print(type(RectangleSingleton))
    print(50*"-")
    r = RectangleSingletonDeco(5,6)
    print(r)
    r1 = RectangleSingletonDeco(7,78)
    print(r1)
    print(hex(id(r)))
    print(hex(id(r1)))
    
    
if __name__=='__main__':
    main()
