def PrimeNo(No):
    Count =0
    for i in range(1,No+1,1):
        if(No%i==0):
            Count=Count+1
    if(Count==2):
        return True
    else:
        return False
def main():
    No=int(input())
    Ans=PrimeNo(No)
    if(Ans==True):
        print("prime number")
    else:
        print("not prime number")
if __name__ == "__main__":
    main()