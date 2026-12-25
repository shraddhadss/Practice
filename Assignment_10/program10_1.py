def Multiplication(No):
    for x in range(1,11,1):
     print(No*x,end=" ")
    
def main():
    Value= int(input())
    Multiplication(Value)
          
if __name__=="__main__":
    main()