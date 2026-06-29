def check_age(age):
    try:
        if age%2==0:
            print(f"The age {age} is even. ")

        else:
            print(f"The age {age} is odd.")
    except ValueError as e:
        print("Invaid age entered: {e}")
while True:
    user_input=int(input("Enter your age: "))
    check_age(user_input)
