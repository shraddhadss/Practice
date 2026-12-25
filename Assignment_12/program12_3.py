def Addition(No1,No2):
    Ans=No1+No2
    return Ans

def Substraction(No1,No2):
    Ans=No1-No2
    return Ans

def Multiplication(No1,No2):
    Ans=No1*No2
    return Ans

def Division(No1,No2):
    Ans=No1//No2
    return Ans

def main():
    Value1= int(input("Enetr First Number: "))
    Value2= int(input("Enter Second Number: "))

    print("Addition is: ",Addition(Value1,Value2))
    print("Substraction is: ",Substraction(Value1,Value2))
    print("Multiplication is: ",Multiplication(Value1,Value2))
    print("Division is: ",Division(Value1,Value2))
          
if __name__=="__main__":
    main()