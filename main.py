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
cursor.execute("""CREATE TABLE cart
                  (cart_id INT AUTO_INCREMENT PRIMARY KEY,
                   product_id INT,
                   name VARCHAR(100) NOT NULL,
                   quantity INT NOT NULL,
                   price DECIMAL(10,2) NOT NULL,
                   FOREIGN KEY (product_id) REFERENCES items(product_id));
               """)
preset_items=[("Wireless Mouse", 50, 799.00),
    ("Mechanical Keyboard", 25, 2499.00),
    ("Gaming Headset", 30, 1899.00),
    ("Full HD Monitor", 15, 8500.00),
    ("USB-C Hub", 100, 1249.00)]
for i in preset_items:
    cursor.execute("INSERT INTO items (name, quantity, price) VALUES (%s, %s, %s)",i)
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
            view_cart()
        elif n==3:
            add_item()
        elif n==4:
            remove_item()
        elif n==5:
            checkout()
        else:
            print("Invalid Input, Try Again...")
            continue

def inv():
    print("-"*22,"MARKETPLACE","-"*22)
    cursor.execute("SELECT * FROM items")
    items = cursor.fetchall()
    print(f"{'ID':<4} | {'Product Name':<26} | {'Qty':<7} | {'Price':<13}")
    print("-"*57)
    for row in items:
        print(f"{row[0]:<4} | {row[1]:<26} | {row[2]:<7} | Rs.{row[3]:<10}")

def view_cart():
    print("-"*22,"SHOPPING CART","-"*22)
    cursor.execute("SELECT cart_id, name, quantity, price FROM cart")
    items = cursor.fetchall()
    print(f"{'Cart ID':<7} | {'Product Name':<25} | {'Qty':<7} | {'Price':<10}")
    print("-"*59)
    for row in items:
        print(f"{row[0]:<7} | {row[1]:<25} | {row[2]:<7} | Rs.{row[3]:<10}")

def add_item():
    print("--- ADD TO CART ---")
    p_id = input("Enter Product ID of item: ")
    cursor.execute("SELECT name, quantity, price FROM items WHERE product_id = %s", (p_id,))
    item = cursor.fetchone()
    if not item:
        print("Product ID not found!")
        input("Press Enter to return to Main Menu...")
        return
    p_name, p_stock, p_price = item
    try:
        p_qty = int(input(f"Enter Quantity (max: {p_stock}): "))
        if p_qty<=0:
            print("Quantity must be greater than 0.")
            input("Press Enter to return to Main Menu...")
            return
        print("Checking stock availability...")
        if p_stock < p_qty:
            print(f"Insufficient stock! Only {p_stock} items left in Marketplace.")
            input("Press Enter to return to Main Menu...")
            return
        cursor.execute("INSERT INTO cart (product_id,name,quantity,price) VALUES (%s,%s,%s,%s)",
                       (p_id,p_name,p_qty,p_price))
        cursor.execute("UPDATE items SET quantity=quantity-%s WHERE product_id=%s",(p_qty, p_id))
        con.commit()
        print(f"Success! Added {p_qty}x '{p_name}' to your cart.")
    except ValueError:
        print("Invalid Input!")
        return
    input("Press Enter to return to Main Menu...")

def remove_item():
    print("--- REMOVE ITEM ---")
    c_id = input("Enter Cart ID of item to remove: ")
    cursor.execute("SELECT product_id, name, quantity FROM cart WHERE cart_id = %s",(c_id,))
    cart_item = cursor.fetchone()
    if not cart_item:
        print("Cart ID not found in your cart.")
        input("Press Enter to return to Main Menu...")
        return
    p_id, p_name, cart_qty = cart_item
    try:
        r_qty = int(input(f"Enter Quantity to remove (Max {cart_qty}): "))
        if r_qty <= 0:
            print("Quantity must be greater than 0.")
            input("Press Enter to return to Main Menu...")
            return
        if r_qty > cart_qty:
            print(f"You cannot remove more than what is in your cart ({cart_qty} items).")
            input("Press Enter to return to Main Menu...")
            return
        print("Processing removal and returning stock to Marketplace...")
        cursor.execute("UPDATE items SET quantity=quantity+%s WHERE product_id = %s",(r_qty, p_id))
        if r_qty==cart_qty:
            cursor.execute("DELETE FROM cart WHERE cart_id = %s",(c_id,))
        else:
            cursor.execute("UPDATE cart SET quantity=quantity-%s WHERE cart_id = %s",(r_qty, c_id))
        con.commit()
        print(f"Success! Removed {r_qty}x '{p_name}' from your cart and returned to stock.")
    except ValueError:
        print("Invalid input!")
    input("Press Enter to return to Main Menu...")

def checkout():
    cursor.execute("SELECT name, quantity, price FROM cart")
    cart_items = cursor.fetchall()
    if not cart_items:
        print("Your cart is empty!")
        input("Press Enter to return to Main Menu...")
        return
    print("-"*26,"INVOICE","-"*27)
    print(f"{'Item Name':<25} | {'Qty':<6} | {'Price':<10} | {'Net Price':<12}")
    print("-"*62)
    grand_total = 0.0
    for row in cart_items:
        p_name, qty, unit_price = row
        net_price=qty*float(unit_price)
        grand_total+=net_price
        print(f"{p_name:<25} | {qty:<6} | Rs.{unit_price:<7.2f} | Rs.{net_price:<9.2f}")
    print("-"*62)
    print(f"{'TOTAL AMOUNT TO BE PAID:':<49} Rs.{grand_total:<12.2f}")
    print("="*62)
    confirm=input("Confirm payment and place order? (yes/no): ").strip().lower()
    if confirm=='yes':
        cursor.execute("TRUNCATE TABLE cart;")
        con.commit()
        print("Order placed successfully! Thank you for shopping with us.")
    else:
        print("Checkout cancelled. Items remain in your cart.")
    input("Press Enter to return to Main Menu...")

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
            sudo_add_product()
        elif n==3:
            print("--- UPDATE PRODUCT PRICE ---")
            sudo_update_price()
        elif n==4:
            print("--- RESTOCK INVENTORY ---")
            sudo_restock()
        else:
            print("Invalid Input, Try Again...")
            continue

def sudo_add_product():
    p_name = input("Enter new Product Name: ")
    p_qty = input("Enter Initial Stock Quantity: ")
    p_price = input("Enter Product Price: ")
    print("Adding to Database...")
    cursor.execute("INSERT INTO items (name, quantity, price) VALUES (%s, %s, %s)",(p_name, p_qty, p_price))
    con.commit()
    print(f"Success! Added {p_qty}x '{p_name}' to Marketplace.")
    input("Press Enter to return to Admin Control Panel...")

def sudo_update_price():
    p_id = input("Enter Product ID to update price: ")
    cursor.execute("SELECT product_id, name, price FROM items WHERE product_id = %s",(p_id,))
    item = cursor.fetchone()
    if not item:
        print("Product not found.")
        input("Press Enter to return to Admin Control Panel...")
        return
    p_id, p_name, p_price = item
    try:
        new_price = float(input("Enter new price: "))
        if new_price<0:
            print("Price cannot be less than 0.")
            input("Press Enter to return to Main Menu...")
            return
        print("Updating Database...")
        cursor.execute("UPDATE items SET price=%s WHERE product_id=%s",(new_price, p_id))
        con.commit()
        print(f"Success! Price updated for '{p_name}' to Rs.{new_price}")
    except ValueError:
        print("Invalid Input!")
    input("Press Enter to return to Admin Control Panel...")

def sudo_restock():
    p_id = input("Enter new Product ID to restock: ")
    cursor.execute("SELECT product_id, name, quantity FROM items WHERE product_id = %s",(p_id,))
    item = cursor.fetchone()
    if not item:
        print("Product not found.")
        input("Press Enter to return to Admin Control Panel...")
        return
    p_id, p_name, p_qty = item
    try:
        new_qty = int(input("Enter net stock quantity: "))
        if new_qty<0:
            print("Quantity cannot be less than 0.")
            input("Press Enter to return to Main Menu...")
            return
        print("Updating Database...")
        cursor.execute("UPDATE items SET quantity = %s WHERE product_id = %s",(new_qty, p_id))
        con.commit()
        print(f"Success! Added {new_qty}x '{p_name}' to Marketplace.")
    except ValueError:
        print("Invalid Input!")
        input("Press Enter to return to Admin Control Panel...")
        return
    input("Press Enter to return to Admin Control Panel...")

welcome()
