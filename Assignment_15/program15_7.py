Length = lambda Name: len(Name) > 5

def main():
    Data = ["Python", "C", "Java", "Machine", "AI", "Programming"]

    print("Input data : ",Data)

    FData= list(filter(Length,Data))

    print("Data after Filter: ",FData)
   
if __name__=="__main__":
    main()