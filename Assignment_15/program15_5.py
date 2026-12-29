from functools import reduce

Maximum= lambda A,B : A if A > B else B

def main():
    Data = [1,2,3,4,5,6]
    print("Input data : ",Data)

    RData = reduce(Maximum, Data)

    print("Data after reduce : ", RData)

   
if __name__=="__main__":
    main()