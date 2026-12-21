#dynamic way list
def summation(values):
    sum=0
    for x in values:

     sum=sum+x
     
     return sum
       
def main():
    
    data=[]  
    
    size =int(input("enter number of elements :"))

    print("please enter the elements :")

    for i in range(size):
        no=int(input()) 
        data.append(no)


    ans=0
    ans=summation(data)
    print("summation is :",ans)

if __name__=="__main__":
    main()