def SumList(Arr):
    Sum = 0

    for i in Arr:
        Sum = Sum + i

    return Sum


def main():
    Size = int(input("Enter number of elements: "))

    Arr = []

    print("Enter the elements:")

    for i in range(Size):
        No = int(input())
        Arr.append(No)

    Result = SumList(Arr)

    print("Addition of all elements is:", Result)


if __name__ == "__main__":
    main()