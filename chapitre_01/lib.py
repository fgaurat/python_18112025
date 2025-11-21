

toto = 12

def hello(name):
    print(name)



def main():

    print("lib.py")
    hello("Fred")

    print("dans lib",__name__)

if __name__ == "__main__":
    main()