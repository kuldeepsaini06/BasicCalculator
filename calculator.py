def calculator(a,b,operator):

    if operator=="+":
        return a+b
    elif operator=="-":
        return a-b
    elif operator=="*":
        return a*b
    elif operator=="/":
        if b==0:
            raise ValueError("Division by zero is not allowed")
        return a/b
    elif operator=="**":
        return a**b
    elif operator=="%":
        if b==0:
            raise ValueError("Division by zero is not allowed")
        return a%b
    else:
        raise ValueError(f"Invalid operator: {operator}")

if __name__=='__main__':
    print("Simple calculator")

    try:
        a=float(input("Enter number: "))
        operator=input("Enter operator: ")
        b= float(input("Enter number"))
        result= calculator(a,b,operator)
        print(f"Result : {result}")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Error: {e}")
