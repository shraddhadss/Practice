Minimum = lambda A, B : A if A<B else B

def main():
    Num1= int(input("Enter first number: "))
    Num2= int(input("Enter second number: "))
    Result = Minimum(Num1,Num2)

    print("Smaller number is: ",Result)

if __name__=="__main__":
    main()
