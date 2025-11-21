import sys
import gc

def main():
    a=1
    print(hex(id(a)))
    
    a=2
    print(hex(id(a)))
    
    b=2
    print(hex(id(b)))
    
    print(sys.getrefcount(15642168781235489431256))
    d = 15642168781235489431256
    print(sys.getrefcount(15642168781235489431256))
    gc.collect()
    print(sys.getrefcount(15642168781235489431256))
    
    s = "Bonjour"
    # s[0] = 'M'
    s = "M"+s[1:]
    
    i=12
    s = "Valeur de i:"+str(i)
    i = int("25")+i
    s = "Valeur de i:"*i
    print(s)
    
    print(50 * '-')
    print(50 * '-')
    
    
    
    
if __name__=='__main__':
    main()
