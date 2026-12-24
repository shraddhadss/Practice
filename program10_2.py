def Summation(No):
    sum = 0
    while(No>0):
      sum = sum + No
      No= No - 1
    return sum

def main():
    Value= int(input())
    Ans= Summation(Value)
    print(Ans)
          
if __name__=="__main__":
    main()