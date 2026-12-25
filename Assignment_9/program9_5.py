def Divisibility(No):
   if(No%3==0 and No%5==0):
    return True
   else:
      return False
def main():
    Value= int(input("Enter Number: "))
    Ans= Divisibility(Value)
    if(Ans==True):
     print("Number is divisible by 3 and 5")
    else:
     print("Number is not divisible by 3 and 5")
        
if __name__=="__main__":
    main()
    
