CheckEven = lambda A : True if A%2==0 else False

def main():
    Num= int(input("Enter number: "))
    Result = CheckEven(Num)

    print(Result)

if __name__=="__main__":
    main()
