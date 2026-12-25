
def checkeven(no):
    return(no%2==0)

def filterX(task,elements):
    result=[]
    for no in elements:
        ret=task(no)
        if (ret==True):
            result.append(no)
    return result        




def main():
    
    data=[1,2,3,4,5,6,]

    print("input data :",data)

    fdata=list(filterX(checkeven,data))

    print("data after filter :",fdata)
if __name__=="__main__":
    main()