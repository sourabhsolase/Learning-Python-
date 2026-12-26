# parallel processing
import threading

def add(a,b):

  
    ans=a+b
    print("Additon is :",ans)

def sub(a,b):
  
    ans=a-b
    print("Substraction is:",(ans) )

def main():

    print("main Tread started ")
    
    t1=threading.Thread(target=add,args=(11,10,))
    t2=threading.Thread(target=sub,args=(11,10,))

    t1.start()
    t2.start()

    print("main Tread terminated ")

if __name__=="__main__":
    main()      
