CntEvenNo= lambda No: No % 2 == 0


def main():
    Data = [1,2,3,4,5,6]
    print("Input data : ",Data)

    FData= list(filter(CntEvenNo,Data))
    
    print("Data after Filter: ",FData)

if __name__=="__main__":
    main()