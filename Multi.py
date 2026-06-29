while True:
    try:
        num1,num2=eval(input("Enter 2 numbers seprated by comma: "))
        result=(num1/num2)
        print("Your Result is:",result)
    except ZeroDivisionError:
        print("Division by 0 is not allowed")
    except SyntaxError:
        print("You need to use comma(example: 1,2)")
    except NameError as e:
        print("The Exception is",e)
    except:
        print("Wrong Input!")
    else:
        print("No Exceptions.")
    finally:
        print("I will run everytime.")

