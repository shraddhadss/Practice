def Grade(Marks):
    if Marks >= 75:
        return "Distinction"
    elif Marks >= 60:
        return "First Class"
    elif Marks >= 50:
        return "Second Class"
    else:
        return "Fail"

def main():
    No = float(input("Enter marks: "))
    Ans = Grade(No)
    print("Grade: ", Ans)

if __name__ == "__main__":
    main()
