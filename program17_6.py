def PatternPrint(No):

    for x in range(No):
        for y in range(No):
            print("*",end=" ")
        No = No-1
        print()
            
def main():
    No = int(input("Enter Number: "))
    
    PatternPrint(No)

if __name__=="__main__":
    main()
