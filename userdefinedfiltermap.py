
def checkeven(no):
    return(no%2==0)

def filterX(task,elements):
    result=[]
    for no in elements:
        ret=task(no)
        if (ret==True):
            result.append(no)
    return result        

def increment(no):
    return no+1

def mapX(task,elements):
    result=[]
   
    for no in elements:
         ret=task(no)
         result.append(ret)
    
    return result    


def main():
    
    data=[1,2,3,4,5,6,]

    print("input data :",data)

    fdata=list(filterX(checkeven,data))
    

    print("data after filter :",fdata)

    mdata=list(mapX(increment,fdata))

    print("Data after map:",mdata)

if __name__=="__main__":
    main()