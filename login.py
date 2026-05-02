class login:

    def __init__(self,an,p):
        from dbconnection import cur_obj
        fetchQuery = " select * from users"
        cur_obj.execute(fetchQuery)
        userData = cur_obj.fetchall()
        for i in userData:
            if i[2] == an and i[4] == p:
             print("f login successfully  {i[1]}")
             from dashboard import dashboard
             dashboard(i)
             break
            else:
             print("invalid credentials")