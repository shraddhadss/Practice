def PerfectNumber(No):
    Sum = 0
    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    if Sum == No:
        return "Perfect Number"
    else:
        return "Not a Perfect Number"

def main():
    No = int(input("Enter a number: "))
    Ans = PerfectNumber(No)
    print(Ans)

if __name__ == "__main__":
    main()
