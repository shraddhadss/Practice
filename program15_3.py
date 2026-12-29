CheckOdd= lambda No : (No%2==1)

def main():
    Data = [1,2,3,4,5,6]
    print("Input data : ",Data)

    FData= list(filter(CheckOdd,Data))

    print("Data after Filter: ",FData)
   
if __name__=="__main__":
    main()