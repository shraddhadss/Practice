def ChkPrime(No):
    count = 0
    for i in range(1, No):
        if No % i == 0:
            count = count+1

    return count

def main():
    no = int(input("Enter the number: "))
    result = ChkPrime(no)
    if(result <=1 ):
        print("Number is prime ")
    else:
        print("Number is not prime ")


if __name__ == "__main__":
    main()