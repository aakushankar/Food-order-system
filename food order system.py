import mysql.connector as m

# Establishing connection to MySQL server
con = m.connect(host="localhost", user="root", password="admin")

# Creating database
mycursor = con.cursor()
mycursor.execute("CREATE DATABASE IF NOT EXISTS food1")
mycursor.execute("USE food1")

# Creating Tables

# Define the Employee table
mycursor.execute("""
    CREATE TABLE IF NOT EXISTS Employee (
        Emp_id INT AUTO_INCREMENT PRIMARY KEY,
        ename VARCHAR(255),
        emp_g VARCHAR(10),
        eage INT,
        emp_phone INT,
        pwd VARCHAR(255)
    )
""")

# Define the Customer table
mycursor.execute("""
    CREATE TABLE IF NOT EXISTS Customer (
        c_id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(255),
        cphone INT,
        payment INT,
        pstatus VARCHAR(20),
        email VARCHAR(255),
        orderid INT,
        date DATE
    )
""")

# Define the Food table
mycursor.execute("""
    CREATE TABLE IF NOT EXISTS Food (
        Food_id INT AUTO_INCREMENT PRIMARY KEY,
        Foodname VARCHAR(255),
        Food_size VARCHAR(20),
        price INT
    )
""")

# Define the OrderFood table
mycursor.execute("""
    CREATE TABLE IF NOT EXISTS OrderFood (
        Orderf_id INT AUTO_INCREMENT PRIMARY KEY,
        C_id INT,
        Emp_id INT,
        Food_id INT,
        Food_qty INT,
        Total_price INT
    )
""")

# Define the fee table
mycursor.execute("""
    CREATE TABLE IF NOT EXISTS fee (
       roll INT AUTO_INCREMENT PRIMARY KEY,
       feedeposit INT,
       month VARCHAR(10)
   )
""")

def Customer():
    L = []
    c_id = int(input("Enter the customer ID number: "))
    L.append(c_id)
    name = input("Enter the Customer Name: ")
    L.append(name)
    cphone = int(input("Enter customer phone number: "))
    L.append(cphone)
    payment = int(input("Enter payment method (1 for credit card, 2 for Debit Card): "))
    L.append(payment)
    ps = input("Enter the payment status: ")
    L.append(ps)  
    email = input("Enter the email id: ")
    L.append(email)
    orderid = int(input("Enter orderid: "))
    L.append(orderid)
    date = input("Enter the Date (YYYY-MM-DD): ")
    L.append(date)
    
    cd = tuple(L)
    
    c = "INSERT INTO Customer (c_id, name, cphone, payment, pstatus, email, orderid, date) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)"
    
    mycursor.execute(c, cd)
    
def Employee():
    L = []
    Emp_id = int(input("Enter the Employee id: "))
    L.append(Emp_id)
    
    ename = input("Enter the Employee Name: ")
    L.append(ename)
    
    emp_g = input("Enter Employee Gender: ")
    L.append(emp_g)
    
    eage = int(input("Enter Employee age: "))
    L.append(eage)
    
    emp_phone = int(input("Enter employee phone number: "))
    L.append(emp_phone)

    pwd = input("Enter the password: ")
    L.append(pwd)

    EMP = tuple(L)  # Convert the list to a tuple

    a = "INSERT INTO Employee (Emp_id, ename, emp_g, eage, emp_phone, pwd) VALUES (%s,%s,%s,%s,%s,%s)"

    mycursor.execute(a, EMP)

def Food():
    L = []
    Food_id = int(input("Enter the Food id: "))
    L.append(Food_id)
    
    Foodname = input("Enter the Food Name: ")
    L.append(Foodname)
    
    Food_size = input("Enter Food size: ")
    L.append(Food_size)
    
    price = int(input("Enter Price of Food: "))
    L.append(price)  
    
    Food = tuple(L)
    
    b = "INSERT INTO Food (Food_id, Foodname, Food_size, price) VALUES (%s,%s,%s,%s)"
    
    mycursor.execute(b, Food)

def OrderFood():
   L = []
   Orderf_id = int(input("Enter the Food Order id: "))
   L.append(Orderf_id)
   
   C_id = int(input("Enter the Customer id: "))
   L.append(C_id)
   
   Emp_id = int(input("Enter Employee id: "))
   L.append(Emp_id)
   
   Food_id = int(input("Enter Food id: "))
   L.append(Food_id)
   
   Food_qty = int(input("Enter Qty: "))
   L.append(Food_qty)
   
   Total_price = int(input("Enter Total_price: "))
   L.append(Total_price)

   OrderFood = tuple(L)

   c = "INSERT INTO OrderFood (Orderf_id, C_id, Emp_id, Food_id, Food_qty, Total_price) VALUES (%s,%s,%s,%s,%s,%s)"

   mycursor.execute(c, OrderFood)

def View():
  print("Select the search criteria:")
  print("1. Employee")
  print("2. Customer")
  print("3. Food")
  print("4. OrderFood")

  ch=int(input("\nEnter your choice (1-4): "))

  if ch == 1:
      Emp_id=int(input("Enter Employee ID: "))
      sql = "SELECT * FROM Employee WHERE Emp_id = %s"
      mycursor.execute(sql, (Emp_id,))
  elif ch == 2:
      c_name=input("Enter Customer Name: ")
      sql = "SELECT * FROM Customer WHERE name = %s"
      mycursor.execute(sql, (c_name,))
  elif ch == 3:
      sql = "SELECT * FROM Food"
      mycursor.execute(sql)
  elif ch == 4:
      food_id=int(input("Enter Food ID: "))
      sql = "SELECT * FROM OrderFood WHERE Food_id = %s"
      mycursor.execute(sql, (food_id,))

  res = mycursor.fetchall()
  
  for x in res:
    print(x)

def MenuSet():
    while True:
        print("\nEnter 1 to Add Employee")
        print("Enter 2 to Add Customer details")
        print("Enter 3 to Add Food Details")
        print("Enter 4 for Food Order")
        print("Enter 5 to view Food booking")
        print("Enter any other number to exit")

        ip=int(input("\nPlease select an option: "))

        if ip == 1:
            Employee()
            con.commit()
            print("\nEmployee details added successfully!")
        elif ip == 2:
            Customer()
            con.commit()
            print("\nCustomer details added successfully!")
        elif ip == 3:
            Food()
            con.commit()
            print("\nFood details added successfully!")
        elif ip == 4:
            OrderFood()
            con.commit()
            print("\nFood order placed successfully!")
        elif ip == 5:
            View()
        else:
          break

MenuSet()

# Closing the connection
con.close()

print("\nThank you!")
