Largest = lambda A,B,C : max(A,B,C)

def main():
    Num1= int(input("Enter number: "))
    Num2= int(input("Enter number: "))
    Num3= int(input("Enter number: "))
    
    Result = Largest(Num1,Num2,Num3)

    print("Largest number is : ",Result)

if __name__=="__main__":
    main()
