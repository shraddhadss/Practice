def ChkGreater(No1,No2):
    if(No1>No2):
        return True
    else:
        return False
def main():
    Value1= int(input("Enter First Number: "))
    Value2= int(input("Enter second Number: "))
    Ans= ChkGreater(Value1,Value2)
    if(Ans==True):
        print("Greater Number is: ",Value1)
    else:
        print("Greater Number is: ",Value2)
        
if __name__=="__main__":
    main()
