import Arithmatic

def main():
    No1 = int(input("Enter first Number: "))
    No2 = int(input("Eneter second Number: "))

    print("Addition is: ",Arithmatic.Add(No1,No2))

    print("Substraction is: ",Arithmatic.Sub(No1,No2))

    print("Multiplication is: ",Arithmatic.Mult(No1,No2))
    
    print("Division is: ",Arithmatic.Div(No1,No2))
   

if __name__=="__main__":
    main()
