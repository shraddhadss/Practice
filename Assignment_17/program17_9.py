def CountDigits(No):
    Count = 0
    Val = No
    while(Val!=0):
      Val = Val//10
      Count = Count + 1

    return Count
     
def main():
    No = int(input("Enter Number: "))
    
    Result = CountDigits(No)
    print("Count of digits is : ",Result)

if __name__=="__main__":
    main()
