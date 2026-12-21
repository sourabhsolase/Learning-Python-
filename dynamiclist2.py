#dynamic way list
def summation(values):

    print("values from summation function :",values)


def main():
    
    data=[]  
    
    size =int(input("enter number of elements :"))

    print("please enter the elements :")

    for i in range(size):
        no=int(input()) 
        data.append(no)
    
     

    ans=summation(data)
    print("the addition is :" ,ans) 
     
if __name__=="__main__":
    main()