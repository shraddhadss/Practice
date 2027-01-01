def Search(Arr , No):
    Freq = 0

    for i in Arr:
        if i == No:
            Freq = Freq + 1

    return Freq


def main():
    Size = int(input("Enter number of elements: "))
    Arr = []

    print("Enter the elements:")

    for i in range(Size):
        No = int(input())
        Arr.append(No)

    No = int(input("Element to search: "))
    
    Result = Search(Arr,No)

    print("Frequency of number is:", Result)


if __name__ == "__main__":
    main()