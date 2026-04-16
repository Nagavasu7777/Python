
try:
    x =3
    int = int(input("enter message :"))
    
    print(x)
except NameError:                    #when program is wrong except block excuted
    print(" not defined")
else:
    print(" something went wrong")    
finally:
    print("completed")        
