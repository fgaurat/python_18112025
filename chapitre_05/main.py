
import traceback


def div(a,b):
    return a/b

def call_div(a,b):
    r = 0
    try:
        print('OPEN LOG FILE')
        r = div(a,b)
    finally:
        print('CLOSE LOG FILE')
    return r

def main():
    try:
        # a=2
        # b=int(input("b: "))
        # c = a/b
        r = call_div(1,0)
        print(r)
    # except ValueError as e:
    #     print("erreur",e)
    # except TypeError as e:
    #     print("erreur",e)
    # except ZeroDivisionError as e:
    #     print("erreur",e)
    #     traceback.print_exc()
    except Exception as e:
        print("erreur",e)
    else:
        print("Pas d'erreur")
    print("La suite du code")
    
if __name__=='__main__':
    main()
