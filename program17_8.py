def PatternPrint(No):

    for x in range(1,No+1):
        for y in range(1,x+1):
            print(y,end=" ")
        print()
        
            
def main():
    No = int(input("Enter Number: "))
    
    PatternPrint(No)

if __name__=="__main__":
    main()
