dis=float(input("Enter travel distance?:"))
cs=input("Enter trave class:")
age=int(input("Enter your age:"))

if cs=="SL":
    a = dis*0.80
    if age>=60:
        con=a*40/100
    elif age<12:
        con=a*50/100
    else:
        con=0
        final= a-con
elif cs=="3A":
    a = dis*2.10
    con=0
    final= a-con
elif cs=="4A":
    a = dis*3.00
    con=0
    final=a-con
else:
    print("Error: Invalid travel class!")
if cs == "SL" or cs == "3A" or cs == "2A":
    print("\n----  Railway Fare Details-------")
    print("Travel Class:",cs)
    print("Passenger Age:",age)
    print("Base Fare:",a)
    print("Concession amount:",con)
    print("Final Fare:",final)