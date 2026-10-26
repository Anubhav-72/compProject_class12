import mysql.connector
con = mysql.connector.connect(host="localhost", user="root", passwd="root")
cursor = con.cursor()
# cursor.execute("CREATE DATABASE testdb;")
# cursor.execute("USE testdb;")
# cursor.execute("CREATE TABLE users (id INT AUTO_INCREMENT PRIMARY KEY, username VARCHAR(255), password VARCHAR(255));")

users = {"A":"123"}
sudo = {"sudo":"sudo"}

def login():
    print("--- USER LOGIN ---")
    while True:
        username = input("Enter Username: ")
        pswd = input("Enter Password: ")
        print("Verifying Database...")
        if (username, pswd) in users.items():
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
        newUsername = input("Enter new username: ")
        if newUsername in users.keys():
            print("This username is already taken")
            input("Please choose a different username...")
            continue
        else:
            break
    while True:
        newpswd = input("Enter password: ")
        check = input("Re-enter password: ")
        if check == newpswd:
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
        if (n==0):
            break
        elif (n==1):
            inv()
        elif (n==2):
            viewCart()
        elif (n==3):
            addItem()
        elif (n==4):
            removeItem()
        elif (n==5):
            checkout()
        else:
            print("Invalid Input, Try Again...")
            continue

def inv():
    print("--- MARKETPLACE ---")
    pass

def viewCart():
    print("--- SHOPPING CART ---")
    pass

def addItem():
    print("--- ADD TO CART ---")
    pID = input("Enter Product ID of item: ")
    quantity = input("Enter Quantity: ")
    print("Checking stock availability...")
    print(f"Success! Added {quantity}x '{pID}' to your cart.")
    input("Press Enter to return to Main Menu...")

def removeItem():
    print("--- REMOVE ITEM ---")
    pID = input("Enter Product ID of item: ")
    quantity = input("Enter Quantity: ")
    print(f"Success! Removed {quantity}x '{pID}' from your cart.")
    input("Press Enter to return to Main Menu...")

def checkout():
    print("--- FINAL INVOICE ---")
    pass

def admin():
    print("--- ADMIN ACCESS ---")
    while True:
        sudoUser = input("Enter admin username: ")
        sudoPswd = input("Enter admin password: ")
        if (sudoUser, sudoPswd) in sudo.items():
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
        if (n==0):
            break
        elif (n==1):
            inv()
        elif (n==2):
            print("--- ADD NEW PRODUCT ---")
            sudoAddProduct()
        elif (n==3):
            print("--- UPDATE PRODUCT PRICE ---")
            sudoUpdatePrice()
        elif (n==4):
            print("--- RESTOCK INVENTORY ---")
            sudoRestock()
        else:
            print("Invalid Input, Try Again...")
            continue

def sudoAddProduct():
    pID = input("Enter new Product ID: ")
    pName = input("Enter new Product Name: ")
    price = input("Enter Product Price: ")
    quantity = input("Enter Initial Stock Quantity: ")
    print("Adding to Database...")
    print(f"Success! Added {quantity}x '{pName}' to Marketplace.")
    input("Press Enter to return to Admin Control Panel...")

def sudoUpdatePrice():
    pID = input("Enter Product ID to modify: ")
    price = input("Enter new Price: ")
    print("Updating Database...")
    print(f"Success! Price updated for '{pID}' to Rs.{price}")
    input("Press Enter to return to Admin Control Panel...")

def sudoRestock():
    pID = input("Enter new Product ID to restock: ")
    quantity = input("Enter quantity to add: ")
    print("Updating Database...")
    print(f"Success! Added {quantity}x '{pID}' to Marketplace.")
    input("Press Enter to return to Admin Control Panel...")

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
    if (n==0):
        input("Press Enter to Exit Program...")
        raise SystemExit()
    elif (n==1):
        login()
        main()
    elif (n==2):
        signup()
        login()
        main()
    elif (n==3):
        admin()
    else:
        print("Invalid Input, Try Again...")
        continue

# cursor.execute("DROP DATABASE testdb;")
cursor.close()
con.close()
