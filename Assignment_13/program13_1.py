def AreaRect(length,bredth):
   Ans = length*bredth
   return Ans

def main():
    No1= int(input("length of rect: "))
    No2= int(input("breadth of rect: "))
    Ans= AreaRect(No1,No2)
    print("Area of rect: ",Ans)
    
          
if __name__=="__main__":
    main()