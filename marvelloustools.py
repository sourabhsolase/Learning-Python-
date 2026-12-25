


def filterX(task,elements):
    result=[]
    for no in elements:
        ret=task(no)
        if (ret==True):
            result.append(no)
    return result        

def mapX(task,elements):
    result=[]
   
    for no in elements:
         ret=task(no)
         result.append(ret)
    
    return result    

#[3,5,7,9]

def reduceX(task,elements):

    add=0
    for no in elements:
        add=task(add,no)

    return add    