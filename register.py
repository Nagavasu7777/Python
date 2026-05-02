class register:


    def __init__(self,name,acc_number,balance,password,c_password):


        from dbconnection import cur_obj

        queryCreatingTable = """
        CREATE TABLE IF NOT EXISTS users (
        customer_id int primary key auto_increment,
        name varchar(50) not null,
        acc_number varchar(50) not null unique,
        balance decimal(10,2) not null,
        password varchar(16) not null
        
        
        )
        """ 
        cur_obj.execute(queryCreatingTable)
        print("tablecreated successfully")

        if password == c_password:
            q = "insert into users(name,acc_number,balance,password) values (%s,%s,%s,%s)"
            d = (name,acc_number,balance,password)
            cur_obj.execute
            from dbconnection import db_con_obj
            print("user registerd successfully")

            if True :
                from login import login
                acc_number = input("enter acc_number")
                password = input("enter password")
                login(acc_number,password)
            else:
                print("invalid credentials")    


