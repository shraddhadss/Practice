Divisible = lambda No: No % 3 == 0 and No % 5 == 0

def main():
    Data = [15, 30, 45, 60, 25, 10, 9, 12]

    print("Input data : ",Data)

    FData= list(filter(Divisible,Data))

    print("Data after Filter: ",FData)
   
if __name__=="__main__":
    main()