from multiprocessing import Pool
import os
import time
def f(x):
    start = time.time()
    t=2
    while time.time()-start < t:
        pass
    
    return x*x


def main():
    print(os.cpu_count())
    with Pool(4) as p:
        print(p.map(f, range(100)))

if __name__=='__main__':
    main()
