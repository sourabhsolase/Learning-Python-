from marvelloustools import *

checkeven=lambda no:(no%2==0)
increment=lambda no:no+1

summation=lambda a,b: a+b

def main():
    
    data=[1,2,3,4,5,6,7,8,9]

    print("input data :",data)

    fdata=list(filterX(checkeven,data))
    

    print("data after filter :",fdata)#[2,4,6,8]

    mdata=list(mapX(increment,fdata))

    print("Data after map:",mdata)#[3,5,7,9]

    rdata=reduceX(summation,mdata)
    print("Data after reduce :",rdata)# 24

if __name__=="__main__":
    main()