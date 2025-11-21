def mult2(the_list):
    r = []
    for i in the_list:
        r.append(i*2)
    
    return r

def item_mult2(i):
    return i*2

def main():
    l = [10,20,30,40,50]
    
    # l2 = mult2(l)
    # l2 = list(map(item_mult2,l))
    # l2 = list(map(lambda i:i*2,l))
    l2 = [i*2 for i in l]
    
    print(l2) # [20,40,60,80,100]
    

if __name__=='__main__':
    main()
