
import os
import multiprocessing

def sumeven():
  
    print("Sumeven process started(t1) with PID",os.getpid)
   
    print("PID of parent of sumeven is :", os.getppid())

def sumodd():
    
    print("Sumodd process started(t2) with PID :",os.getpid)
    print("PID of parent of sumOdd is :", os.getppid())
    
def main():
    
    print("main Process started With PID :",os.getpid())

    print("PID od parent process of main process is :",os.getppid())

 
    t1=multiprocessing.Process(target=sumeven) 
    t2=multiprocessing.Process(target=sumodd)

    t1.start()
    t2.start()

    t1.join()
    t2.join()



    print("main Process termined ...")

    
if __name__=="__main__":
    main()
