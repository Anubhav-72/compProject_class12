import mysql.connector
con = mysql.connector.connect(host="localhost", user="root", passwd="root")
cursor = con.cursor()
cursor.execute("CREATE DATABASE testdb;")
cursor.execute("USE testdb;")
cursor.execute("CREATE TABLE users (id INT AUTO_INCREMENT PRIMARY KEY, username VARCHAR(255), password VARCHAR(255));")
# Create New User
def signup():
    username=input("Enter your username: ")
    passwd=input("Enter your password: ")
    cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s);",(username,passwd))
# View Users
def view_users():
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    for row in users:
        print(row)
signup()
view_users()
cursor.execute("DROP DATABASE testdb;")
cursor.close()
con.close()
