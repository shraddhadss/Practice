def ChkNum(No):
 if(No%2==0):
  print("Number is Even")
 else:
  print("Number is Odd")


def main():
 No = int(input("Enter a Number: "))
 ChkNum(No)

if __name__=="__main__":
 main()
  