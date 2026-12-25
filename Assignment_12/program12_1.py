def CheckVowel_const(Char):
    if(Char=="a" or Char=="e" or Char=="i" or Char=="o" or Char=="u" or Char=="A" or Char=="E" or Char=="I" or Char=="O" or Char=="U" ):
     return True
    else:
       return False

def main():
    Char=str(input())
    Ans=CheckVowel_const(Char)
    if(Ans==True):
     print("vowel")
    else:
     print("constant")

if __name__ == "__main__":
    main()