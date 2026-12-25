
checkeven=lambda no:(no%2==0)

def filterX(task,elements):
    result=[]
    for no in elements:
        ret=task(no)
        if (ret==True):
            result.append(no)
    return result        
increment=lambda no:no+1

def mapX(task,elements):
    result=[]
   
    for no in elements:
         ret=task(no)
         result.append(ret)
    
    return result    

summation=lambda a,b: a+b
#[3,5,7,9]

def reduceX(task,elements):

    add=0
    for no in elements:
        add=task(add,no)

    return add    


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