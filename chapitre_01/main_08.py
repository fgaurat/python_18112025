def main():
    # value = int(input('value: '))
    
    if (value := int(input('value: '))) and value >5:
        print(">5")

if __name__=='__main__':
    main()
