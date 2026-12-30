def AdditionOfFactors(No):
    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    return Sum


def main():
    no = int(input("Enter the number: "))
    result = AdditionOfFactors(no)

    print("Addition of factors is:", result)


if __name__ == "__main__":
    main()