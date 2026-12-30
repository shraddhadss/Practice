def EvenNum(count):
  for x in range(2,30,2):
    if(count<=10):
     print(x,end=" ")
     count = count+1

def main():
 no = 1
 EvenNum(no)

if __name__=="__main__":
 main()
  