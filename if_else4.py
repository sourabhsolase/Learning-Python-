age=int(input("Enter the age:"))

if((age>=0)and(age<=10)):
    print("free for ticket")
elif((age>=11)and(age<=40)):
    print("need to pay 1000 for ticket")
elif((age>=41)and(age<=65)):
    print("need to pay 700 for ticket")
else:
    print("need to pay 500 for ticket ")        