def CountDigits(No):
    sum = 0
    Val = No
    while(Val!=0):
      Digit = Val % 10
      Val = Val//10
      sum = sum + Digit

    return sum
     
def main():
    No = int(input("Enter Number: "))
    
    Result = CountDigits(No)
    print("Count of digits is : ",Result)

if __name__=="__main__":
    main()
