def EvenNo(No):
    for No in range(2, No + 1, 2):
     print(No, end=" ")

def main():
    Value = int(input())
    EvenNo(Value)

if __name__ == "__main__":
    main()