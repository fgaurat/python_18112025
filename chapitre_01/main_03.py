import copy

def main():
    l = [10,20,30,40,50]
    print(len(l))
    print(l[len(l)-1])
    print(l[-1])
    
    print(l[2:4]) # [2:[
    print(l[4:]) # [2:[
    # l2 = l[:]
    
    l1 = l[:]
    l[0] = 1000
    print(l)
    print(l1)
    
    l = [
        [10,20,30],
        [40,50,60],
        [70,80,90]
    ]
    l1 = l[:]
    l1 = copy.deepcopy(l)
    l[1][1] = 1000
    # l.copy()
    
    print(l)
    print(l1)
    
if __name__=='__main__':
    main()
