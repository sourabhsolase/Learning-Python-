
import time
import multiprocessing

def sumeven(no):
    sum=0
    print("Sumeven thread started(t1)")
    for i in range(2,no,2):
        sum=sum+i
   
    print("sum of even elements :",sum)

def sumodd(no):
    sum=0
    print("Sumodd thread started(t2)")

    for i in range(1,no,2):
        sum=sum+i
    print("sum of Odd elements :",sum)  

def main():
    print("main tread started ...")

    starttime=time.perf_counter()

   
    t1=multiprocessing.Process(target=sumeven,args=(90000000,)) 
    t2=multiprocessing.Process(target=sumodd,args=(90000000,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    endtime=time.perf_counter()

    
    print(f"time required :{endtime-starttime : .4f}")


    print("main tread termined ...")

    
if __name__=="__main__":
    main()
