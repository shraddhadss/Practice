import MarvellousNum

def ListPrime(Arr):
    Sum = 0

    for i in Arr:
        if MarvellousNum.ChkPrime(i):
            Sum = Sum + i

    return Sum


def main():
    Size = int(input("Enter number of elements: "))

    Arr = []

    print("Enter the elements:")

    for i in range(Size):
        No = int(input())
        Arr.append(No)

    Result = ListPrime(Arr)

    print("Addition of prime numbers is:", Result)


if __name__ == "__main__":
    main()