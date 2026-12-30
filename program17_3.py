def Factorial(No):
    fact = 1
    for x in range(1,No+1):
        fact = fact*x
    return fact
       
            
def main():
    No = int(input("Enter Number: "))  
    result = Factorial(No)
    print("Factorial is: ",result)

if __name__=="__main__":
    main()
