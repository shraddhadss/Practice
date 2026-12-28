Maximum = lambda A, B : A if A>B else B

def main():
    Num1= int(input("Enter first number: "))
    Num2= int(input("Enter second number: "))
    Result = Maximum(Num1,Num2)

    print("Greater number is: ",Result)

if __name__=="__main__":
    main()
