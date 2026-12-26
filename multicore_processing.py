import time
import multiprocessing


def sumcube(no):

 sum=0

 for i in range(1,no+1):
    sum=sum+(i**3)
 
 return sum

def main():
   
  
   
   data=[10000000,20000000,30000000,40000000,50000000]
   result=[]
   pobj=multiprocessing.Pool()
   result=pobj.map(sumcube,data )

   pobj.close()

   pobj.join()

   print(result)


if __name__=="__main__":
  main()