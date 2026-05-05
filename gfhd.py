
import sqlite3

conn = sqlite3.connect("inventa.db")
cursor = conn.cursor()
conn.execute("PRAGMA foreign_keys = ON")   # comand PRAGMA used to enable frein key access
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Admin(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name VARCHAR UNIQUE,
               email VARCHAR,
               role INTEGER UNIQUE,
               password VARCHAR)
            ''')
conn.commit()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Authentication(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name VARCHAR UNIQUE,
               email VARCHAR,
               address VARCHAR,
               phone_number INTEGER UNIQUE,
               password TEXT 
                
               )
            ''')

conn.commit()
# USED TO UPDATE GOODS ,eg. ADD, DELETE, VIEW, UPDATE GOODS 
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Goods_management(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               gname VARCHAR,
               modelno VARCHAR,
               price INTEGER,
               expiry_date TEXT,
               brand TEXT,
               quantity INTEGER,
               warranty_code TEXT
               )
            ''')
conn.commit()

# worked on the basis f the foreign key name "goods management" reference fromt the table Goods management

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Sales_management(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               goods_management_id INTEGER,
               product_name TEXT,
               price INTEGER,
               quantity INTEGER,
               brand TEXT,
               company_discount TEXT,
               FOREIGN KEY (goods_management_id) REFERENCES Goods_management(id)
  )             
''')
conn.commit()
# used to update goods to cart from goods management table also reference from the Authentification table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Cart(
             id INTEGER PRIMARY KEY AUTOINCREMENT,
             user_id INTEGER,
             goods_management_id INTEGER,
             cart_quantity INTEGER,
             FOREIGN KEY (user_id) REFERENCES Authentication(id),
             FOREIGN KEY (goods_management_id) REFERENCES Goods_management(id)            
             UNIQUE(user_id,goods_management_id)
                )
             ''')


conn.commit()
conn.close()                                                # price is already in goods table

def admin():
    conn = sqlite3.connect("inventa.db")
    cursor = conn.cursor()                    
                                                            #   ADMIN REGISTRATION
    name = input("Enter your name:-\t")
    email = input("Enter your email:-\t")
    password  = input("Enter your password:-\t")

    cursor.execute('''
        INSERT INTO Admin(
                   name,email,role,password )
        VALUES(?,?,1,?)''',(name,email,password))
    print("ADMIN SUCCESSFULLY ADDED✅")
    conn.commit()
# admin()


def adminlogin ():
    name = input("Enter your user name:-\t").upper()
    password = input("Enter your password:-\t").lower()

    conn = sqlite3.connect("inventa.db")
    cursor = conn.cursor()                            #     ADMIN LOGIN

    cursor.execute('''
        SELECT id FROM Admin WHERE name = ? AND password = ?''',(name,password))
    Admin = cursor.fetchone()
    if Admin:
        return Admin[0]
    else:
        print("Invalid entry❌")


def updatepassword():
    conn = sqlite3.connect("inventa.db")
    cursor = conn.cursor()

    up = input("Are you sure want to update password!!!!!  if yes 'y'  if no 'n' : y/n\n\t\t➡️ ")

    if up == "y":
        new_password = input("Enter new password:-\t")
        cursor.execute('''
        UPDATE Admin SET password = ? 
        ''',(new_password,))
        print("Password change successfully✅")
    if up == "n":
        print("...........................\nno changes accured👍")
        return
    conn.commit()
   

# updatepassword()
# adminlogin()

def registration ():
    conn = sqlite3.connect("inventa.db")
    cursor = conn.cursor()
    try :        
        name = input("Enter your name:-\t")                        #    USER REGISTRATION 
        email = input("Enter your email:-\t")                      
        address = input("Enter your address:-\t")
                
        try:    
                phone_number = int(input("Enter your phone number:-\t"))
        except ValueError:
                print("There is a value error acured❌.Re-enter your datas\n............................................")
                return

        password = input("Enter your password:-\t")
        cursor.execute('''
                INSERT INTO  Authentication(
                        name,email,address,phone_number,password)
                        VALUES(?,?,?,?,?)''',(name,email,address,phone_number,password,))
        print("USER REGISTERD SUCCESSFULLY👍\n.............................")
        conn.commit()
    
    except sqlite3.IntegrityError as error:
        conn.rollback()
        print("Intergrity error accured recheqe your entry")

        if "UNIQUE" in str(error):
            print("❌Name or Phone number are allready exists")
            return registration()
    finally:
        conn.close()

# registration()

def userloging ():
    print("WELCOME TO USER loging INTERFACE")
    name = input("Enter your name:-\t")
    password = input("Enter your password:-\t")
    conn = sqlite3.connect("inventa.db")                #     USER LOGIN
    cursor = conn.cursor()

    cursor.execute('''
        SELECT id FROM Authentication WHERE name = ? AND password = ?''',(name,password))
    
    Authentication = cursor.fetchone()
    if Authentication:
        return Authentication[0]
    else:
        print("Invalid user❌")

def usnewpassword():
    conn = sqlite3.connect("inventa.db")
    cursor = conn.cursor()

    us = input("Are you sure want to change password!!!! y/n\n\t\t:-\t")

    if us == "y":
        us_pass = input(".......................\nEnter your new password:-\t")
        cursor.execute('''
            UPDATE Authentication SET password = ? 
            ''',(us_pass,))
        print("password updated successfully✅")
    if us == "n":
        print("No changes accured:-")
        return
    conn.commit()

# userloging()

def addgoods ():
    conn = sqlite3.connect("inventa.db")
    cursor = conn.cursor()

    gname = input("Enter your product name:-\t")
    modelno = input("Enter your model_no:- \t")                               #     ADD GOODS
    try:
        price = int(input("Enter price in integers:- \t"))
    except ValueError:
        print("Error accured in your value❌.Re enter the data\n............................................")
        if ValueError:
            return addgoods()
        else:
            pass
    
    expiry_date = input("Enter expiary date(dd/mm/yyyy):- \t")
    brand = input("Enter brand:- \t")
    quantity = int(input("Enter quantity in numbers:- \t"))
    warranty_code = input("Enter your warranty code:- \t")
    cursor.execute('''
        INSERT INTO Goods_management(
                   gname,modelno,price,expiry_date,brand,quantity,warranty_code)
                   VALUES(?,?,?,?,?,?,?)''',(gname,modelno,price,expiry_date,brand,quantity,warranty_code))
    print("Task added✅")
    conn.commit()
    conn.close()

# addgoods()

def viewgoods ():
    conn = sqlite3.connect("inventa.db")           #      VIEW GOODS
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM Goods_management
    ''')
    data = cursor.fetchall()
    for i in data:
        print("\ngoods id / name / model no / price / expiry date / brand / quantity / warrenty code")
        print(i)
        print("goods found⬆️")

# viewgoods()

def searchgoods ():
    conn = sqlite3.connect("inventa.db")
    cursor = conn.cursor()
    try:
        task_id = int(input("Enter your task id:-\t"))        #     SEARCH GOODS
    except ValueError:
        print("There is a value error in your entry please re_try")
        if ValueError:
            return searchgoods()
        else:
            pass
    
    cursor.execute('''
        SELECT * FROM Goods_management WHERE id = ?
        ''',(task_id,))
    data = cursor.fetchone()
    print("task found✅\n.............\n",data)

# searchgoods()

def updategoods ():
    conn = sqlite3.connect("inventa.db")
    cursor = conn.cursor()
    try: 
        product_id  = int(input("Enter product id:-\t"))
    except ValueError:
        print("➡️Your product id should be entered in numbers,words not alowed.Try again")
        if ValueError:
            return updategoods()
        else:
            pass
    newprod_name = input('Enter your new name:\t')                 #update goods
    new_price = int(input("Enter new price:-\t"))
    new_expiry_date = input("Enter new expiry date(dd/mm/yyyy):-\t")
    
    cursor.execute('''
        UPDATE Goods_management SET gname = ?, price = ?, expiry_date = ? WHERE id =?
    ''',(newprod_name,new_price,new_expiry_date,product_id))
    conn.commit()
    print("task updated✅")

# updategoods()

def deletegoods ():
    conn = sqlite3.connect("inventa.db")
    cursor = conn.cursor()                                            # delete goods
    try:
        goods_id = int(input("Enter your goods_id:-\t"))
    except ValueError:
        print("➡️For product deletion enter your goods id in numbers,words not alowed")
        if ValueError:
            return deletegoods()
        else:
            pass
    ch = input("do you realy want to delete this product\ty/n ➡️ ")
    if ch == "y":
        cursor.execute('''
                DELETE FROM Goods_management WHERE id = ?''',(goods_id,))
        print("Task deleted✅")
    else:
        print("Task not deleted❌")
    conn.commit()

# deletegoods()

def cart(user_id):
    conn = sqlite3.connect("inventa.db")
    cursor = conn.cursor()                                         # show cart details ,Join funcion
    cursor.execute('''
        SELECT Authentication.name,
                Goods_management.gname,                
                   Goods_management.price,
                   Cart.cart_quantity 
        FROM Cart
                   JOIN Authentication ON Cart.user_id = Authentication.id
                   JOIN Goods_management ON Cart.goods_management_id = Goods_management.id
       WHERE Cart.user_id = ? ''',(user_id,))
    rows = cursor.fetchall()

    if not rows:
        print("Your cart is emty add some goods😊")
    else:
        print("\n\t\t YOUR CART⬇️ ")
        for row in rows:
            print(f"User➡️: {row[0]}, Product➡️: {row[1]}, Price➡️: {row[2]}, Quantity➡️: {row[3]}")

    conn.close()
  


# ADD CART WITH UPDATE 
def add_cart(user_id):
    print(user_id)
    import sqlite3
    conn = sqlite3.connect("inventa.db")
    cursor = conn.cursor()
    
    conn.execute("PRAGMA foreign_keys = ON")

    try:
        goods_id = int(input("Enter your product id to cart:➡️\t"))           # error handling
    except ValueError:
        print("➡️ for add goods enter product id in numbers,word not alowed.try again")
        if ValueError:
            return add_cart()
        else:
            pass
    try:
        quantity = int(input("Enter yor quantity in Numbers:➡️\t"))
    except ValueError:
        print("➡️ you shuld enter your quantity in numbers, Try again")
        if ValueError:
            return add_cart()
        else:
            pass
    cursor.execute('''
        SELECT gname, quantity FROM Goods_management WHERE id = ?
    ''', (goods_id,))
    
    product = cursor.fetchone()

    if not product:
        print("INVALID ENTRY ❌ ADD CORRECT PRODUCT ID\n... ... ... ... ... ... ... ... ... ... ... ...")
        return
    
    product_name, stock = product

    cursor.execute('''
        SELECT cart_quantity FROM Cart
        WHERE user_id = ? AND goods_management_id = ?
    ''', (user_id, goods_id))

    existing = cursor.fetchone()

    if existing:
        new_qty = existing[0] + quantity

        if new_qty > stock:
            print("❌ Not enough stocks rechek the goods menu")
            return

    else:
        if quantity > stock:
            print("❌ Not enough stock")
            return

        cursor.execute('''
            INSERT INTO Cart(user_id, goods_management_id, cart_quantity)
            VALUES (?, ?, ?)
        ''', (user_id, goods_id, quantity))

        print(f"✅ {product_name} succesfully added to cart")

    conn.commit()
    conn.close()

def main ():
     while True:       
        print('WELCOME TO INVENTORY MANAGEMENT SYSTEM')
        print("_  _  _  _  _  _  _  _  _  _  _  _  _  _  ")
        print("what do you wand to do😊\nYou are autherized to⬇️\n..............................")
        try:
            choice = int(input("1.Addgoods\n2.view goods\n3.search goods\n4.update goods\n5.Delete goods\n6.Add admin\n7.view customer\n8.update password\n9.Exit\n\t\t:-"))
        except ValueError :
            print("Enter task id only⚠️")
            return main()
        if choice == 1:
            addgoods()
        elif choice == 2:
            viewgoods()
        elif choice == 3:
            searchgoods()
        elif choice == 4:                        #for admin
            updategoods()
        elif choice == 5:
            deletegoods()
        elif choice == 6:
            admin()
        elif choice == 7:
            viecustomers()
        elif choice == 8:
            updatepassword()
        elif choice == 9:
            break
        else:
            print("Invalid choice❌")
# main()  
def viecustomers(): 
    conn = sqlite3.connect("inventa.db")
    cursor = conn.cursor()

    cursor.execute('''
        SELECT * FROM Authentication''')
    data = cursor.fetchall()
    for i in data:
        print("CUSTOMER DETAILS FOUND✅")
        print(i)

def customer(user_id):
    while True:
        print("WELCOME TO THE INVENTARIES\nwhy are you here\n... ... .. ... ... ... ... ... ... ... ... ")
        print("\t YOU ARE AUTHERIZED TO⬇️")
        try:
            opt = int(input("1.View goods\n2.Search goods\n3.Add_cart\n4.View cart\n5.update password\n6.Exit\n\t\t\t:-"))
        except ValueError:
            print("➡️ enter task number only")
            if ValueError:
                return customer(user_id)
            else:
                pass
        if opt == 1:
            viewgoods()                           # for customer
        elif opt == 2:
            searchgoods()
        elif opt == 3:
            add_cart(user_id)
        elif opt == 4:
            cart(user_id)
        elif opt == 5:
            usnewpassword()
        elif opt == 6:
            break
        else:
            print("Invalid entry❌choose from autherized options")


def main1 ():
    print("WELCOME TO THE INVENTORY MANAGEMENT SYSTEM\n...  ...  ...  ...  ...  ...  ...  ...  ...  ...")
    print("\t\tWHO YOU ARE\n\t\t-----------")
    cho = int(input("Please make sure you are 🤗\n\t1.Admin\n\t2.User\n"))

    if cho ==1:
        print("WELCOME ADMIN LOGIN INTERFACE\nTo access you must need to loging👍\n..............................")
        user = adminlogin()
        if user:
            main()

    if cho ==2:
       while True:
            print("WELCOME USER INTERFACE🤗\n.................................")
            print("Furthe access you need to register\nif alredy have a account login")
            cos = input("Enter _r_for registration _l_ for loging:-\tr/l\t").lower()
            if cos == "r":
                registration()
            if cos == "l":
                cus = userloging()
                if cus:
                    customer(cus)
                
main1()
