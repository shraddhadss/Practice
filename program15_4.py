from functools import reduce

Addition= lambda A,B : A+B

def main():
    Data = [1,2,3,4,5,6]
    print("Input data : ",Data)

    RData = reduce(Addition, Data)

    print("Data after reduce : ", RData)

   
if __name__=="__main__":
    main()