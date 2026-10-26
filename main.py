import mysql.connector
con = mysql.connector.connect(host="localhost", user="root", passwd="root")
cursor = con.cursor()
cursor.execute("CREATE DATABASE ecom_db;")
cursor.execute("USE ecom_db;")
cursor.execute("""CREATE TABLE users 
                  (id INT AUTO_INCREMENT PRIMARY KEY, 
                   username VARCHAR(255), 
                   password VARCHAR(255));
               """)
cursor.execute("""CREATE TABLE sudo 
                  (id INT AUTO_INCREMENT PRIMARY KEY, 
                   sudo_username VARCHAR(255), 
                   sudo_password VARCHAR(255));
               """)
cursor.execute("INSERT INTO sudo (sudo_username, sudo_password) VALUES (%s, %s)", ("sudo", "sudo"))
cursor.execute("""CREATE TABLE items 
                  (product_id INT AUTO_INCREMENT PRIMARY KEY,
                   name VARCHAR(100) NOT NULL,
                   quantity INT NOT NULL,
                   price DECIMAL(10,2) NOT NULL);
               """)
preset_items=[("Wireless Mouse", 50, 799.00),
    ("Mechanical Keyboard", 25, 2499.00),
    ("Gaming Headset", 30, 1899.00),
    ("Full HD Monitor", 15, 8500.00),
    ("USB-C Hub", 100, 1249.00)]
for item in preset_items:
    cursor.execute("INSERT INTO items (name, quantity, price) VALUES (%s, %s, %s)",item)
con.commit()

def exit_program():
    cursor.execute("DROP DATABASE ecom_db;")
    cursor.close()
    con.close()
    raise SystemExit()

def welcome():
    while True:
        print("""
--- WELCOME ---
0. Exit
1. Login
2. Sign up
3. Admin Access
""")
        try:
            n = int(input("Enter your choice: "))
        except:
            print("Invalid Input, Try Again...")
            continue
        if n==0:
            input("Press Enter to Exit Program...")
            exit_program()
        elif n==1:
            login()
            main()
        elif n==2:
            signup()
            login()
            main()
        elif n==3:
            admin()
        else:
            print("Invalid Input, Try Again...")
            continue

def login():
    print("--- USER LOGIN ---")
    while True:
        username = input("Enter Username: ").strip()
        password = input("Enter Password: ")
        print("Verifying Database...")
        cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (username,password))
        user=cursor.fetchone()
        if user:
            print("Login Successful! Welcome back,",username)
            input("Press Enter to continue to Main Menu...")
            break
        else:
            print("Invalid Username or Password")
            input("Try Again...")
            continue

def signup():
    print("--- CREATE NEW ACCOUNT ---")
    while True:
        new_uname = input("Enter new username: ").strip()
        cursor.execute("SELECT * FROM users WHERE username = %s",(new_uname,))
        user=cursor.fetchone()
        if user:
            print("This username is already taken")
            input("Please choose a different username...")
            continue
        else:
            break
    while True:
        new_pass = input("Enter password: ")
        check = input("Re-enter password: ")
        if check == new_pass:
            cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)",(new_uname, new_pass))
            print("Account created successfully!")
            break
        else:
            print("The passwords don't match, Try again...")
            continue

def main():
    while True:
        print("""
--- Main Menu ---
0. Logout
1. View Marketplace
2. View Cart
3. Add Item to Cart
4. Remove Item from Cart
5. Checkout & Invoice
""")    
        try:
            n = int(input("Enter your choice: "))
        except:
            print("Invalid Input, Try Again...")
            continue
        if n==0:
            break
        elif n==1:
            inv()
        elif n==2:
            viewCart()
        elif n==3:
            addItem()
        elif n==4:
            removeItem()
        elif n==5:
            checkout()
        else:
            print("Invalid Input, Try Again...")
            continue

def inv():
    print("-"*21,"MARKETPLACE","-"*21)
    cursor.execute("SELECT * FROM items")
    items = cursor.fetchall()
    print(f"{'ID':<5} | {'Product Name':<25} | {'Qty':<8} | {'Price':<10}")
    print("-"*55)
    for row in items:
        print(f"{row[0]:<5} | {row[1]:<25} | {row[2]:<8} | ₹{row[3]:<10.2f}")

def viewCart():
    print("-" * 20, "SHOPPING CART", "-" * 20)

def addItem():
    print("--- ADD TO CART ---")
    p_id = input("Enter Product ID of item: ")
    p_qty = input("Enter Quantity: ")
    print("Checking stock availability...")
    print(f"Success! Added {p_qty}x '{p_id}' to your cart.")
    input("Press Enter to return to Main Menu...")

def removeItem():
    print("--- REMOVE ITEM ---")
    p_id = input("Enter Product ID of item: ")
    p_qty = input("Enter Quantity: ")
    print(f"Success! Removed {p_qty}x '{p_id}' from your cart.")
    input("Press Enter to return to Main Menu...")

def checkout():
    print("--- FINAL INVOICE ---")

def admin():
    print("--- ADMIN ACCESS ---")
    while True:
        sudo_user = input("Enter admin username: ")
        sudo_pass = input("Enter admin password: ")
        cursor.execute("SELECT * FROM sudo WHERE sudo_username = %s AND sudo_password = %s", (sudo_user, sudo_pass))
        user = cursor.fetchone()
        if user:
            print("Authentication Successful!")
            print("Access Granted. Loading Admin Control Panel...")
            break
        else:
            print("Authentication Failed!")
            input("Press Enter to try again...")
            continue
    while True:
        print("""
--- Admin Control Panel ---
0. Log Out (Exit Admin Mode)
1. View Inventory Stock
2. Add New Product to Market
3. Update Product Price
4. Restock Existing Product Quantity
""")
        try:
            n = int(input("Enter your choice: "))
        except:
            print("Invalid Input, Try Again...")
            continue
        if n==0:
            break
        elif n==1:
            inv()
        elif n==2:
            print("--- ADD NEW PRODUCT ---")
            sudoAddProduct()
        elif n==3:
            print("--- UPDATE PRODUCT PRICE ---")
            sudoUpdatePrice()
        elif n==4:
            print("--- RESTOCK INVENTORY ---")
            sudoRestock()
        else:
            print("Invalid Input, Try Again...")
            continue

def sudoAddProduct():
    p_name = input("Enter new Product Name: ")
    p_qty = input("Enter Initial Stock Quantity: ")
    p_price = input("Enter Product Price: ")
    print("Adding to Database...")
    cursor.execute("INSERT INTO items (name, quantity, price) VALUES (%s, %s, %s)",(p_name, p_qty, p_price))
    con.commit()
    print(f"Success! Added {p_qty}x '{p_name}' to Marketplace.")
    input("Press Enter to return to Admin Control Panel...")

def sudoUpdatePrice():
    # add a while loop, to hand the case of wrong p_id
    p_id = input("Enter Product ID to update price: ")
    new_price = input("Enter new price: ")
    print("Updating Database...")
    cursor.execute("UPDATE items SET price = %s WHERE product_id = %s",(new_price, p_id))
    con.commit()
    cursor.execute("SELECT name FROM items WHERE product_id = %s", (p_id,))
    result = cursor.fetchone()
    p_name = result[0]
    print(f"Success! Price updated for '{p_name}' to Rs.{new_price}")
    input("Press Enter to return to Admin Control Panel...")

def sudoRestock():
    p_id = input("Enter new Product ID to restock: ")
    new_qty = input("Enter net stock quantity: ")
    print("Updating Database...")
    cursor.execute("UPDATE items SET quantity = %s WHERE product_id = %s",(new_qty, p_id))
    con.commit()
    cursor.execute("SELECT name FROM items WHERE product_id = %s", (p_id,))
    result = cursor.fetchone()
    p_name = result[0]
    print(f"Success! Added {new_qty}x '{p_name}' to Marketplace.")
    input("Press Enter to return to Admin Control Panel...")

welcome()
