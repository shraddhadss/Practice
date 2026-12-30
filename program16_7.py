def Divisible(No):
 if(No%5==0):
  return True
 else:
  return False


def main():
 No = int(input("Enter a Number: "))
 Ans = Divisible(No)
 print(Ans)

if __name__=="__main__":
 main()
  