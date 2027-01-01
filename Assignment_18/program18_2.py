def Maximum(Arr):
    Max = Arr[0]

    for i in Arr:
        if i > Max:
            Max = i

    return Max


def main():
    Size = int(input("Enter number of elements: "))

    Arr = []

    print("Enter the elements:")

    for i in range(Size):
        No = int(input())
        Arr.append(No)

    Result = Maximum(Arr)

    print("Maximum number is:", Result)


if __name__ == "__main__":
    main()