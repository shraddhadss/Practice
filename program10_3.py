def Factorial(No):
    fact = 1
    while(No>0):
      fact = fact*No
      No= No - 1
    return fact

def main():
    Value= int(input())
    Ans= Factorial(Value)
    print(Ans)
          
if __name__=="__main__":
    main()