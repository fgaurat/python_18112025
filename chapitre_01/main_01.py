# import lib
from lib import toto


# HelloWorld = UpperCamelCase, PascalCase => Class
# helloWorld = camelCase
# hello_world = snack_case
# hello-world = kebab-case


titi = 12

def main():
    global titi
    if True:
        a=2
    titi = "autre chose"
    print("dans le main",titi)
    # a
    print(a)
    # toto = "un autre toto"
    # lib.hello("Fred aussi")
    # print(toto)

if __name__=='__main__':
    print("avant",titi)
    main()
    print("après",titi)



