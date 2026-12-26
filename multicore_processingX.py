import time
import multiprocessing
import os

def sumcube(no):

 sum=0
 print("PID is :",os.getpid())
 for i in range(1,no+1):
    sum=sum+(i**3)
 
 return sum

def main():
   print("PID of main process is :",os.getpid())
   starttime=time.perf_counter()
   
   data=[10000000,20000000,30000000,40000000,50000000]
   result=[]
   pobj=multiprocessing.Pool()
   result=pobj.map(sumcube,data )

   pobj.close()

   pobj.join()

   print(result)
   endtime=time.perf_counter()
   print(f"time required :{endtime-starttime:.4f}")


if __name__=="__main__":
  main()