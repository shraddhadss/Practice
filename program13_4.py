def Binary(No):
    Ans = ""
    while No > 0:
        Rem = No % 2
        Ans = str(Rem) + Ans
        No = No // 2

    return Ans

def main():
    No = int(input("Enter a number: "))
    Ans = Binary(No)
    print("Binary equivalent: ", Ans)

if __name__ == "__main__":
    main()
