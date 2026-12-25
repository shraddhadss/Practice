def AreaCircle(radius):
   Ans = 3.14*radius*radius
   return Ans

def main():
    No= float(input("Radius of Circle: "))
    Ans= AreaCircle(No)
    print("Area of circle: ",Ans)
    
          
if __name__=="__main__":
    main()