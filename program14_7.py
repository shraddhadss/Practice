Divisible = lambda A : True if A%5==0 else False

def main():
    Num= int(input("Enter number: "))
    Result = Divisible(Num)

    print(Result)

if __name__=="__main__":
    main()
