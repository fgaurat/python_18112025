# def add(values:list)->int:
def add(*values:tuple)->int:
    """
    return the sum of values
    """
    print(values)
    r = 0
    for v in values:
        r+=v
    
    return r

# def hello(name,firstname:Optional[str]="fred"):
def hello(**kwargs): # pack
    print(kwargs)
    print("Hello",kwargs['name'],kwargs['firstname'])

def f(a,b,/):  # pos only
    print(a,b)

def f1(*,a,b):  # kw only
    print(a,b)


# def f2(a,b):pos and kw

# def f(a,b,/,c,d,*,e,f)

def main():
    l = [10,20,30,40,50]
    # r = add(l)
    # print(r) # 150

    r = add(*l)
    r = add(10,20,30,40,50)
    print(r) # 150
    
    a,*b,c = 10,20,30,40,50
    print(a,b,c)
    
    # ValueError: not enough values to unpack (expected 3, got 2)
    # a,b,c = 10,20
    
    # C'est moche
    # a,b,*c = [*l]
    print(*l,sep=';')

    # hello("GAURAT","Frédéric")
    data = {'name': 'GAURAT', 'firstname': 'Frédéric'}
    hello(name="GAURAT",firstname="Frédéric")
    hello(firstname="Frédéric",name="GAURAT")
    hello(**data) # unpack
    
    s = "Bonjour {name} {firstname}".format(name="GAURAT",firstname="fred")
    s = "Bonjour {name} {firstname}".format(**data)
    print(s)
    
    # f(a=12,b=89) 
if __name__=='__main__':
    main()
