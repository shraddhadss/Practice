def OddNo(No):
    for No in range(1, No + 1, 2):
     print(No, end=" ")

def main():
    Value = int(input())
    OddNo(Value)

if __name__ == "__main__":
    main()