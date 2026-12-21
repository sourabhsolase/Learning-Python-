from functools import reduce

checkeven= lambda no:(no%2==0)

incriment=lambda no: no +1

summation=lambda a,b:a+b

    

def main():
    data=[1,2,3,4,5,6]

    print("input data :",data)
 
    fdata=list(filter(checkeven,data))    
    print("data after filter :",fdata)
 
    mdata=list(map(incriment,fdata))
    print("data after map",mdata) 

    rdata=reduce(summation,mdata)
    print("data after reduce : ", rdata)

if __name__=="__main__" :
       main()
        