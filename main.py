import mysql.connector
con = mysql.connector.connect(host="localhost", user="root", passwd="root")
cursor = con.cursor()
cursor.execute("DROP DATABASE IF EXISTS ecom_db;")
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
query="INSERT INTO sudo (sudo_username, sudo_password) VALUES (%s, %s)"
cursor.execute(query, ("sudo", "sudo"))
cursor.execute("""CREATE TABLE items
                  (product_id INT AUTO_INCREMENT PRIMARY KEY,
                   name VARCHAR(100) NOT NULL,
                   quantity INT NOT NULL,
                   price DECIMAL(10,2) NOT NULL);
               """)
cursor.execute("""CREATE TABLE cart
                  (cart_id INT AUTO_INCREMENT PRIMARY KEY,
                   user_id INT NOT NULL,
                   product_id INT,
                   name VARCHAR(100) NOT NULL,
                   quantity INT NOT NULL,
                   price DECIMAL(10,2) NOT NULL,
                   FOREIGN KEY (user_id) REFERENCES users(id),
                   FOREIGN KEY (product_id) REFERENCES items(product_id));
               """)
preset_items=[("Wireless Mouse", 50, 799.00),
    ("Mechanical Keyboard", 25, 2499.00),
    ("Bluetooth Speaker", 35, 1599.00),
    ("Coffee Mug", 70, 349.00),
    ("Power Bank", 35, 1499.00),
    ("Full HD Monitor", 15, 8500.00)]
for i in preset_items:
     query="INSERT INTO items (name, quantity, price) VALUES (%s, %s, %s)"
     cursor.execute(query,i)
con.commit()

def exit_program():
    cursor.execute("DROP DATABASE ecom_db;")
    cursor.close()
    con.close()
    raise SystemExit()

def welcome():
    while True:
        print("---WELCOME---")
        print("0. Exit")
        print("1. Login")
        print("2. Sign up")
        print("3. Admin Access")
        try:
            n = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid Input, Try Again...")
            continue
        if n==0:
            input("Press Enter to Exit Program...")
            exit_program()
        elif n==1:
            user_id = login()
            main(user_id)
        elif n==2:
            signup()
            user_id = login()
            main(user_id)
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
        query="SELECT * FROM users WHERE username = %s AND password = %s"
        cursor.execute(query,(username,password))
        user=cursor.fetchone()
        if user:
            print("Login Successful! Welcome back,",username)
            input("Press Enter to continue to Main Menu...")
            return user[0]
        else:
            print("Invalid Username or Password")
            input("Try Again...")
            continue

def signup():
    print("--- CREATE NEW ACCOUNT ---")
    while True:
        new_uname = input("Enter new username: ").strip()
        query="SELECT * FROM users WHERE username = %s"
        cursor.execute(query,(new_uname,))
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
            query="INSERT INTO users (username, password) VALUES (%s, %s)"
            cursor.execute(query,(new_uname, new_pass))
            con.commit()
            print("Account created successfully!")
            break
        else:
            print("The passwords don't match, Try again...")
            continue

def main(user_id):
    while True:
        print("---MAIN MENU---")
        print("0. Logout")
        print("1. View Marketplace")
        print("2. View Cart")
        print("3. Add Item to Cart")
        print("4. Remove Item from Cart")
        print("5. Checkout & Invoice")
        try:
            n = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid Input, Try Again...")
            continue
        if n==0:
            break
        elif n==1:
            inv()
        elif n==2:
            view_cart(user_id)
        elif n==3:
            add_item(user_id)
        elif n==4:
            remove_item(user_id)
        elif n==5:
            checkout(user_id)
        else:
            print("Invalid Input, Try Again...")
            continue

def inv():
    print("-"*22,"MARKETPLACE","-"*22)
    cursor.execute("SELECT * FROM items")
    items = cursor.fetchall()
    print("{:<4} | {:<26} | {:<7} | {:<13}".format('ID', 'Product Name', 'Qty', 'Price'))
    print("-"*57)
    for row in items:
        print("{:<4} | {:<26} | {:<7} | Rs.{:<10}".format(row[0], row[1], row[2], row[3]))

def view_cart(user_id):
    print("-"*22,"SHOPPING CART","-"*22)
    query="SELECT cart_id, name, quantity, price FROM cart WHERE user_id = %s"
    cursor.execute(query,(user_id,))
    items = cursor.fetchall()
    print("{:<7} | {:<25} | {:<7} | {:<10}".format('Cart ID', 'Product Name', 'Qty', 'Price'))
    print("-"*59)
    for row in items:
        print("{:<7} | {:<25} | {:<7} | Rs.{:<10}".format(row[0], row[1], row[2], row[3]))

def add_item(user_id):
    print("--- ADD TO CART ---")
    try:
        p_id = int(input("Enter Product ID of item: "))
    except ValueError:
        print("Invalid Product ID! Please enter a whole number.")
        input("Press Enter to return to Main Menu...")
        return
    query="SELECT name, quantity, price FROM items WHERE product_id = %s"
    cursor.execute(query,(p_id,))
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
        query="INSERT INTO cart (user_id, product_id, name, quantity, price) VALUES (%s,%s,%s,%s,%s)"
        cursor.execute(query,(user_id, p_id, p_name, p_qty, p_price))
        query="UPDATE items SET quantity=quantity-%s WHERE product_id=%s"
        cursor.execute(query,(p_qty, p_id))
        con.commit()
        print(f"Success! Added {p_qty}x '{p_name}' to your cart.")
    except ValueError:
        print("Invalid Input!")
        return
    input("Press Enter to return to Main Menu...")

def remove_item(user_id):
    print("--- REMOVE ITEM ---")
    try:
        c_id = int(input("Enter Cart ID of item to remove: "))
    except ValueError:
        print("Invalid Cart ID! Please enter a whole number.")
        input("Press Enter to return to Main Menu...")
        return
    query="SELECT product_id, name, quantity FROM cart WHERE cart_id = %s AND user_id = %s"
    cursor.execute(query,(c_id, user_id))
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
        query="UPDATE items SET quantity=quantity+%s WHERE product_id = %s"
        cursor.execute(query,(r_qty, p_id))
        if r_qty==cart_qty:
            query="DELETE FROM cart WHERE cart_id = %s AND user_id = %s"
            cursor.execute(query,(c_id, user_id))
        else:
            query="UPDATE cart SET quantity=quantity-%s WHERE cart_id = %s AND user_id = %s"
            cursor.execute(query,(r_qty, c_id, user_id))
        con.commit()
        print(f"Success! Removed {r_qty}x '{p_name}' from your cart and returned to stock.")
    except ValueError:
        print("Invalid input!")
    input("Press Enter to return to Main Menu...")

def checkout(user_id):
    query="SELECT name, quantity, price FROM cart WHERE user_id = %s"
    cursor.execute(query,(user_id,))
    cart_items = cursor.fetchall()
    if not cart_items:
        print("Your cart is empty!")
        input("Press Enter to return to Main Menu...")
        return
    print("-"*26,"INVOICE","-"*27)
    print("{:<25} | {:<6} | {:<10} | {:<12}".format('Item Name', 'Qty', 'Price', 'Net Price'))
    print("-"*62)
    grand_total = 0.0
    for row in cart_items:
        p_name, qty, unit_price = row
        net_price=qty*float(unit_price)
        grand_total+=net_price
        print("{:<25} | {:<6} | Rs.{:<7.2f} | Rs.{:<9.2f}".format(p_name, qty, unit_price, net_price))
    print("-"*62)
    print("{:<49} Rs.{:<12.2f}".format('TOTAL AMOUNT TO BE PAID:', grand_total))
    print("="*62)
    confirm=input("Confirm payment and place order? (yes/no): ").strip().lower()
    if confirm=='yes':
        query="DELETE FROM cart WHERE user_id = %s"
        cursor.execute(query,(user_id,))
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
        query="SELECT * FROM sudo WHERE sudo_username = %s AND sudo_password = %s"
        cursor.execute(query,(sudo_user, sudo_pass))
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
        print("---ADMIN CONTROL PANEL---")
        print("0. Log Out (Exit Admin Mode)")
        print("1. View Inventory Stock")
        print("2. Add New Product to Market")
        print("3. Update Product Price")
        print("4. Restock Existing Product Quantity")
        try:
            n = int(input("Enter your choice: "))
        except ValueError:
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
    try:
        p_qty = int(input("Enter Initial Stock Quantity: "))
        p_price = float(input("Enter Product Price: "))
    except ValueError:
        print("Invalid input! Quantity must be a whole number and price must be numeric.")
        input("Press Enter to return to Admin Control Panel...")
        return
    if p_qty < 0:
        print("Quantity cannot be less than 0.")
        input("Press Enter to return to Admin Control Panel...")
        return
    if p_price < 0:
        print("Price cannot be less than 0.")
        input("Press Enter to return to Admin Control Panel...")
        return
    print("Adding to Database...")
    query="INSERT INTO items (name, quantity, price) VALUES (%s, %s, %s)"
    cursor.execute(query,(p_name, p_qty, p_price))
    con.commit()
    print(f"Success! Added {p_qty}x '{p_name}' to Marketplace.")
    input("Press Enter to return to Admin Control Panel...")

def sudo_update_price():
    try:
        p_id = int(input("Enter Product ID to update price: "))
    except ValueError:
        print("Invalid Product ID! Please enter a whole number.")
        input("Press Enter to return to Admin Control Panel...")
        return
    query="SELECT product_id, name, price FROM items WHERE product_id = %s"
    cursor.execute(query,(p_id,))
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
        query="UPDATE items SET price=%s WHERE product_id=%s"
        cursor.execute(query,(new_price, p_id))
        con.commit()
        print(f"Success! Price updated for '{p_name}' to Rs.{new_price}")
    except ValueError:
        print("Invalid Input!")
    input("Press Enter to return to Admin Control Panel...")

def sudo_restock():
    try:
        p_id = int(input("Enter new Product ID to restock: "))
    except ValueError:
        print("Invalid Product ID! Please enter a whole number.")
        input("Press Enter to return to Admin Control Panel...")
        return
    query="SELECT product_id, name, quantity FROM items WHERE product_id = %s"
    cursor.execute(query,(p_id,))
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
        query="UPDATE items SET quantity = %s WHERE product_id = %s"
        cursor.execute(query,(new_qty, p_id))
        con.commit()
        print(f"Success! Stock quantity for '{p_name}' has been updated to {new_qty}.")
    except ValueError:
        print("Invalid Input!")
        input("Press Enter to return to Admin Control Panel...")
        return
    input("Press Enter to return to Admin Control Panel...")

welcome()
