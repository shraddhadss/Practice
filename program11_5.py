def Palindrome(No):
    rev =0
    Value=No
    while(Value>0):
        Digit=Value%10
        rev =(rev*10)+Digit
        Value=Value//10
    if(No==rev):
     return True
    else:
       return False

def main():
    No=int(input())
    Ans=Palindrome(No)
    if(Ans==True):
     print("Palindrome ")
    else:
     print("Not Palindrome")

if __name__ == "__main__":
    main()