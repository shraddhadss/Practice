CheckOdd = lambda A : True if A%2==1 else False

def main():
    Num= int(input("Enter number: "))
    Result = CheckOdd(Num)

    print(Result)

if __name__=="__main__":
    main()
