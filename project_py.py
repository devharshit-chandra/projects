import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="xiics2024"
)
mycursor = mydb.cursor()
def space():
    for i in range(80):
        print("=",end="")
    print()
def space2():
    print("="*80)
def insert_shop():
    space()
    print('ADDING NEW shop DETAIL')
    a = input("enter shop id :: ")
    b = input("enter shop name :: ")
    c = input("enter shop category :: ")
    d = input("enter shop sector :: ")
    values = (a, b, c, d)
    sql = 'INSERT INTO shop (shop_id, shop_name, shop_cat, shop_sector) VALUES (%s, %s, %s, %s);'
    mycursor.execute(sql, values)
    mydb.commit()
    print("\n                                       Data added successfully")
def update_shop():
    space()
    a = int(input("Enter 1 to update shop name\nEnter 2 to update shop category\nEnter 3 to update shop sector\nEnter your choice :: "))
    if a == 1:
        x = input("Enter shop ID to update name :: ")
        y = input("Enter new shop name :: ")
        sql = 'UPDATE shop SET shop_name = %s WHERE shop_id = %s;'
        val = (y, x)
        mycursor.execute(sql, val)
        mydb.commit()
        print("\n                                       Updated successfully")
    elif a == 2:
        x = input("Enter shop ID to update category :: ")
        y = input("Enter new shop category :: ")
        sql = 'UPDATE shop SET shop_cat = %s WHERE shop_id = %s;'
        val = (y, x)
        mycursor.execute(sql, val)
        mydb.commit()
        print("\n                                       Updated successfully")
    elif a == 3:
        x = input("Enter shop ID to update sector :: ")
        y = input("Enter new shop sector :: ")
        sql = 'UPDATE shop SET shop_sector = %s WHERE shop_id = %s;'
        val = (y, x)
        mycursor.execute(sql, val)
        mydb.commit()
        print("\n                                       Updated successfully")
    else:
        print("Invalid input")
def fetch_shop():
    a = int(input('Enter 1 to fetch all data\nEnter 2 to fetch data by a specific field\nEnter your choice :: '))
    if a == 1:
        mycursor.execute('SELECT * FROM shop;')
        fields=['shop id','shop name','shop category','shop sector']
        for i in fields:
            print('%-30s'%i,end=" ")
        print()
        space2()
        rows = mycursor.fetchall()
        for i in rows:
            for j in i:
                print('%-30s'%j,end=" ")
            print()
    elif a == 2:
        x = int(input("Enter 1 to search by shop ID\nEnter 2 to search by shop name\nEnter 3 to search by shop category\nEnter 4 to search by shop sector\nEnter your choice :: "))
        if x == 1:
            b = input("Enter shop ID :: ")
            val = (b,)
            sql = 'SELECT * FROM shop WHERE shop_id = %s;'
            mycursor.execute(sql, val)
            fields=['shop id','shop name','shop category','shop sector']
            for i in fields:
                print('%-30s'%i,end=" ")
            print()
            space2()
            rows = mycursor.fetchall()
            for i in rows:
                for j in i:
                    print('%-30s'%j,end=" ")
                print()
        elif x == 2:
            b = input("Enter shop name :: ")
            val = (b,)
            sql = 'SELECT * FROM shop WHERE shop_name = %s;'
            mycursor.execute(sql, val)
            fields=['shop id','shop name','shop category','shop sector']
            for i in fields:
                print('%-30s'%i,end=" ")
            print()
            space2()
            rows = mycursor.fetchall()
            for i in rows:
                for j in i:
                    print('%-30s'%j,end=" ")
                print()
        elif x == 3:
            b = input("Enter shop category :: ")
            val = (b,)
            sql = 'SELECT * FROM shop WHERE shop_cat = %s;'
            mycursor.execute(sql, val)
            fields=['shop id','shop name','shop category','shop sector']
            for i in fields:
                print('%-30s'%i,end=" ")
            print()
            space2()
            rows = mycursor.fetchall()
            for i in rows:
                for j in i:
                    print('%-30s'%j,end=" ")
                print()
        elif x == 4:
            b = input("Enter shop sector :: ")
            val = (b,)
            sql = 'SELECT * FROM shop WHERE shop_sector = %s;'
            mycursor.execute(sql, val)
            fields=['shop id','shop name','shop category','shop sector']
            for i in fields:
                print('%-30s'%i,end=" ")
            print()
            space2()
            rows = mycursor.fetchall()
            for i in rows:
                for j in i:
                    print('%-30s'%j,end=" ")
                print()
        else:
            print("Invalid input")
def del_shop():
    space()
    a = int(input("Enter 1 to delete all data\nEnter 2 to delete by shop ID\nEnter 3 to delete by shop name\nEnter your choice :: "))
    if a == 1:
        mycursor.execute('DELETE FROM shop;')
        mydb.commit()
        print("All data deleted successfully")
    elif a == 2:
        b = input("Enter shop ID :: ")
        val = (b,)
        sql = 'DELETE FROM shop WHERE shop_id = %s;'
        mycursor.execute(sql, val)
        mydb.commit()
        print(f"shop ID {b} deleted successfully")
    elif a == 3:
        b = input("Enter shop name :: ")
        val = (b,)
        sql = 'DELETE FROM shop WHERE shop_name = %s;'
        mycursor.execute(sql, val)
        mydb.commit()
        print(f"shop name {b} deleted successfully")
    else:
        print("Invalid input")
def modify_shop():
    x=int(input("enter 1 to add shop details ::\nenter 2 to update shop details ::\nenter 3 to delete shop details\nenter your choice ::"))
    if x==1:
        insert_shop()
    elif x==2:
        update_shop()
    elif x==3:
        del_shop()
    else:
        print('invalid input')
def insert_employee():
    space()
    a = input("Enter employee ID :: ")
    b = input("Enter employee name :: ")
    c = input("Enter sector :: ")
    values = (a, b, c)
    sql = 'INSERT INTO employee (employee_id, employee_name, sector) VALUES (%s, %s, %s);'
    mycursor.execute(sql, values)
    mydb.commit()
    print("\n                                       employee data added successfully")
def update_employee():
    space()
    a = int(input("Enter 1 to update employee name\nEnter 2 to update sector\nEnter your choice: "))
    if a == 1:
        x = input("Enter employee ID to update name :: ")
        y = input("Enter new employee name :: ")
        sql = 'UPDATE employee SET employee_name = %s WHERE employee_id = %s;'
        val = (y, x)
        mycursor.execute(sql, val)
        mydb.commit()
        print("\n                                       employee name updated successfully")
    elif a == 2:
        x = input("Enter employee ID to update sector :: ")
        y = input("Enter new sector :: ")
        sql = 'UPDATE employee SET sector = %s WHERE employee_id = %s;'
        val = (y, x)
        mycursor.execute(sql, val)
        mydb.commit()
        print("\n                                       Sector updated successfully")
    else:
        print("Invalid input")
def fetch_employee():
    a = int(input('Enter 1 to fetch all employee data\nEnter 2 to fetch data by specific field\nEnter your choice :: '))
    if a == 1:
        mycursor.execute('SELECT * FROM employee;')
        fields=['employee id','employee name','employee sector']
        for i in fields:
            print('%-30s'%i,end=" ")
        print()
        space2()
        rows = mycursor.fetchall()
        for i in rows:
            for j in i:
                print('%-30s'%j,end=" ")
            print()
    elif a == 2:
        x = int(input("Enter 1 to search by employee ID\nEnter 2 to search by employee name\nEnter 3 to search by sector\nEnter your choice :: "))
        if x == 1:
            b = input("Enter employee ID :: ")
            val = (b,)
            sql = 'SELECT * FROM employee WHERE employee_id = %s;'
            mycursor.execute(sql, val)
            fields=['employee id','employee name','employee sector']
            for i in fields:
                print('%-30s'%i,end=" ")
            print()
            space2()
            rows = mycursor.fetchall()
            for i in rows:
                for j in i:
                    print('%-30s'%j,end=" ")
                print()
        elif x == 2:
            b = input("Enter employee name :: ")
            val = (b,)
            sql = 'SELECT * FROM employee WHERE employee_name = %s;'
            mycursor.execute(sql, val)
            fields=['employee id','employee name','employee sector']
            for i in fields:
                print('%-30s'%i,end=" ")
            print()
            space2()
            rows = mycursor.fetchall()
            for i in rows:
                for j in i:
                    print('%-30s'%j,end=" ")
                print()
        elif x == 3:
            b = input("Enter sector :: ")
            val = (b,)
            sql = 'SELECT * FROM employee WHERE sector = %s;'
            mycursor.execute(sql, val)
            fields=['employee id','employee name','employee sector']
            for i in fields:
                print('%-30s'%i,end=" ")
            print()
            space2()
            rows = mycursor.fetchall()
            for i in rows:
                for j in i:
                    print('%-30s'%j,end=" ")
                print()
        else:
            print("Invalid input")
def del_employee():
    space()
    a = int(input("Enter 1 to delete all employee data\nEnter 2 to delete by employee ID\nEnter 3 to delete by employee name\nEnter your choice :: "))
    if a == 1:
        mycursor.execute('DELETE FROM employee;')
        mydb.commit()
        print("All employee data deleted successfully")
    elif a == 2:
        b = input("Enter employee ID :: ")
        val = (b,)
        sql = 'DELETE FROM employee WHERE employee_id = %s;'
        mycursor.execute(sql, val)
        mydb.commit()
        print(f"employee ID {b} deleted successfully")
    elif a == 3:
        b = input("Enter employee name :: ")
        val = (b,)
        sql = 'DELETE FROM employee WHERE employee_name = %s;'
        mycursor.execute(sql, val)
        mydb.commit()
        print(f"employee name {b} deleted successfully")
    else:
        print("Invalid input")
def modify_emps():
    x=int(input("enter 1 to add employee details ::\nenter 2 to update employee details ::\nenter 3 to delete employee details\nenter your choice ::"))
    if x==1:
        insert_employee()
    elif x==2:
        update_employee()
    elif x==3:
        del_employee()
    else:
        print('invalid input')
def insert_orders():
    space()
    print("ADDING  NEW ORDER    ::  \n")
    a=int(input("Enter new O_ID    ::  "))
    b=input("Enter Customer Name    ::  ")
    c=input("Enter Customer Ph No.    ::  ")
    d=input("Enter Date:")
    e=float(input("Enter Price:"))
    sql="insert into orders(O_ID,Customer_Name,Customer_Ph_No,Date,Price) values(%s,%s,%s,%s,%s)"
    val=(a,b,c,d,e)
    mycursor.execute(sql,val)
    mydb.commit()
    print("\n                                       Order Added Sucessfully")
def update_orders():
    space()
    print("UPDATING PREVIOUS ORDER::\n")
    l=["Customer_Name","Customer_Ph_No","Date","Price"]
    for j in range(1,5):
        print("Enter",j,"to change",l[j-1])
    x=int(input("\nEnter your choice::"))
    print()
    y=input("Enter O_ID for updating value ::  ")
    if x==1:
        a='customer_name'
        z=input("Enter updated Customer Name ::  ")
    elif x==2:
        a='customer_ph_no'
        z=int(input("Enter updated Customer Ph No. ::  "))
    elif x==3:
        a='date'
        z=input("Enter updated Date ::  ")
    elif x==4:
        a='price'
        z=float(input("Enter updated Price ::  "))
    else:
        print("Invalid Input")
    sql='update orders set '+a+'=%s where o_id=%s;'
    val=(z,y)
    mycursor.execute(sql,val)
    print("\n                                       Value Updated")
    mydb.commit()
def del_orders():
    space()
    print("DELETING EXISTING ORDER  ::\n")
    x=input('Enter O_ID for deletion  :: ')
    mycursor.execute('delete from orders where o_id='+x)
    print("\n                                       Deletion Completed\n")
    mydb.commit()
def modify_orders():
    print("EDITING MENU::\n")
    a=['add new order','update previous order','delete/refund existing order']
    for i in a:
        print("Press",a.index(i)+1,"to",i)
    n=int(input("\nEnter Choice::"))
    print()
    if n==1:
        insert_orders()
    elif n==2:
        update_orders()
    elif n==3:
        del_orders()
    else:
        print("Invalid Input")
def fetch_orders():
    l=["O_ID","Customer_Name","Customer_Ph_No","Date","Price"]
    print("Enter 1 to print complete table\nEnter 2 to get particular order details")
    x=input("Enter your choice  ::   ")
    a=""
    if "1" in x:
        sql="select * from orders;"
        mycursor.execute(sql)
    elif int(x)>2:
        print("Invalid Input")
    else:
        s=input("Enter O_Id to which to want to see  ::  ")
        sql="select * from orders where o_id="+s
        mycursor.execute(sql)
    table=mycursor.fetchall()
    print()
    for s in range(80):
        print("=",end="")
    print()
    for x in table:
        for k in x:
            print("%-30s"%k,end="")
        print()
while True:
    space()
    print("PLEASE SELECT FROM THE GIVEN OPTIONS")
    print("Enter 1 to enter EDITING MENU or to make changes and add employee data\nEnter 2 to show employee data")
    print("Enter 3 to enter EDITING MENU or to make changes and add shop data\nEnter 4 to show shop data")
    print("Enter 5 to enter EDITING MENU or to make changes and add order detail\nEnter 6 to show orders data table\nEnter 'Exit' to Exit")
    space()
    x=input("Enter your choice  :: ")
    print()
    if x=="1":
        modify_emps()
    elif x=="2":
        fetch_employee()
    elif x=="3":
        modify_shop()
    elif x=="4":
        fetch_shop()
    elif x=="5":
        modify_orders()
    elif x=="6":
        fetch_orders()
    elif x.upper()=="EXIT":
        break
    else:
        print("Invalid Input")
    print()
    space()
    print()
