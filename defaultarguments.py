def area(radius,PI):
  result=None
  result=PI*radius*radius

  return result

def main():

    ans=area(10.5,3.14)
main()
    print("area of circle is :",ans)
  
    ans=area(PI=3.14,radius=10.5) #keyword 
    
    print("area of circle is :",ans)

if __name__=="__main__":
    main()

