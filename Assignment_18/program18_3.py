def Minimum(Arr):
    Min = Arr[0]

    for i in Arr:
        if i < Min:
            Min = i

    return Min


def main():
    Size = int(input("Enter number of elements: "))

    Arr = []

    print("Enter the elements:")

    for i in range(Size):
        No = int(input())
        Arr.append(No)

    Result = Minimum(Arr)

    print("Minimum number is:", Result)


if __name__ == "__main__":
    main()