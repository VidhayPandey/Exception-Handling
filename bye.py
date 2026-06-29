Valid=False
while not Valid:
    try:
        num=int(input("Enter a number: "))
        while num%2==0:
            print("Bye")
        Valid=True
    except ValueError:
        print("Invalid")
    
