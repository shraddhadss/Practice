def Check(No):
 if(No==0):
  print("Zero")
 elif(No>0):
  print("Positive Number")
 else:
  print("Negative Number")


def main():
 No = int(input("Enter a Number: "))
 Check(No)

if __name__=="__main__":
 main()
  