    dis=float(input("Enter travel distance?:"))
    cs=input("Enter trave class:")
    a = dis*0.80
    b = dis*2.10
    c = dis*3.00

    if cs=="SL":
        print("SL at Rs. 0.80 per km, Price: Rs.",a)
    elif cs=="3A":
        print("3A at Rs. 2.10 per km, Price: Rs.",b)
    elif cs=="2A":
        print("2A at Rs. 3.00 per km, Price: Rs.",c)