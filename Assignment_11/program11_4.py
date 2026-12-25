def ReverseNo(No):
    rev =0
    while(No>0):
        Digit=No%10
        rev =(rev*10)+Digit
        No=No//10
    return rev

def main():
    No=int(input())
    Ans=ReverseNo(No)
    print(Ans)

if __name__ == "__main__":
    main()