import time

def sumeven(no):
    sum=0
    for i in range(2,no,2):
        sum=sum+i
   
    print("sum of even elements :",sum)

def sumodd(no):
    sum=0
    for i in range(1,no,2):
        sum=sum+i
    print("sum of Odd elements :",sum)  

def main():
    starttime=time.perf_counter()
    
    sumeven(900000000)
    sumodd(900000000)

    endtime=time.perf_counter()

    print(f"time required :{endtime-starttime : .4f}")

    
if __name__=="__main__":
    main()
