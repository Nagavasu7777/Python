print("choose option below")
print(" 1.register")
print(" 2.login")


i = int(input("choose above one option:--"))
from register import register

if i == 1:
    name = input("enter name :---")
    acc_number = input("enter acc number---")
    balance = input("enter balance;---")
    password = input("enter password:----")
    c_password = input("enter c_password:---")
    register(name,acc_number,balance,password,c_password)
elif i ==2:
    from login import login
    acc_number = input("enter acc_num:--")    
    password = input("enter password")
    login(acc_number,password)
    


