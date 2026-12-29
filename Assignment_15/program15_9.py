from functools import reduce

product= lambda No1, No2: No1 * No2

def main():
    Data = [1,2,3,4,5,6]
    print("Input data : ",Data)

    RData = reduce(product, Data)

    print("Data after reduce : ", RData)

   
if __name__=="__main__":
    main()