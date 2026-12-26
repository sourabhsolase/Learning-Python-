# serial processing

def add(a,b):

  
    ans=a+b
    print("Additon is :",ans)

def sub(a,b):
  
    ans=a-b
    print("Substraction is:",(ans) )

def main():

    print("main Tread started ")

    add(11,12)

    sub(11,10)

    print("main Tread terminated ")

if __name__=="__main__":
    main()      
