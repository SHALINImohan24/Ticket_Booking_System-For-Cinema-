from pymysql import *
from tabulate import tabulate
from datetime import datetime


def register():
    print("=== REGISTER ===")
    ch = int(input("1. Register as Admin\n2. Register as User\n3. Exit\nSelect any one: "))

    if ch == 1:
        try:
            username = input("Enter Username: " )
            password = input("Enter Password: ")
            con = connect(host="localhost", user="root", password="accord", database="cinema_db")
            q = "INSERT INTO admin (username, password) VALUES (%s, %s)"
            cur = con.cursor()
            cur.execute(q, (username, password))
            con.commit()
            print("Admin Registered Successfully!")
        except Exception as e:
            print(e)

    elif ch == 2:
        try:
            username = input("Enter Username: ")
            password = input("Enter Password: ")
            phoneno = input("Enter Phone No: ")
            con = connect(host="localhost", user="root", password="accord", database="cinema_db")
            
            q = "INSERT INTO user (username, password, phoneno) VALUES (%s, %s, %s)"
            cur = con.cursor()
            cur.execute(q, (username, password, phoneno))
            con.commit()
            print("User Registered Successfully!")
        except Exception as e:
            print(e)
        finally:
            con.close()

    elif ch == 3:
        print("Exiting Registration...")
        return
    else:
        print("Invalid Choice!")
        
        
def login():
  
    print("=== LOGIN ===")
    ch = int(input("1. Login as Admin\n2. Login as User\n3.Exit\nSelect any One:"))
    
    if(ch == 1):
        try:
            username = input("Enter Username: " )
            password = input("Enter Password: ")
            con = connect(host="localhost", user="root", password="accord", database="cinema_db")
            q = "SELECT * FROM admin WHERE username=%s and password=%s"
            cur = con.cursor()
            cur.execute(q,(username,password))
            res = cur.fetchone()
            if res: 
                print(f"Welcome Admin {username}!")
                admin_menu()
            else:
                print("Invalid Username or Password")
        except Exception as e:
            print(e)
        finally:
            cur.close()
            con.close()
            
    elif(ch == 2):
        try:
            username = input("Enter Username: " )
            password = input("Enter Password: ")
            phoneno = int(input("Enter Phoneno: "))
            con = connect(host="localhost", user="root", password="accord", database="cinema_db")
            q = "SELECT * FROM user WHERE username=%s and password=%s and phoneno=%s"
            cur = con.cursor()
            cur.execute(q,(username,password,phoneno))
            res = cur.fetchone()
            if res: 
                print(f"Welcome User {username}!")
                user_menu()
            else:
                print("Invalid Username or Password or Phoneno")
        except Exception as e:
            print(e)
        finally:
            cur.close()
            con.close() 
            
    elif(ch == 3):
        print("You are Exited")
    else:
        print("Invalid Choise")
        

def admin_menu():
    while True:
        print("\n===== ADMIN MENU =====")
        print("1. Add Movie")
        print("2. View Movies")
        print("3. Update Movie")
        print("4. Delete Movie")
        print("5. View Bookings")
        print("0. Logout")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_movie()
        elif choice == '2':
            view_movies()
        elif choice == '3':
            update_movie()
        elif choice == '4':
            delete_movie()
        elif choice == '5':
            view_bookings()
        elif choice == '0':
            print("Admin logged out.\n")
            break
        else:
            print("Invalid choice. Please try again.\n")

def user_menu():
    while True:
        print("\n===== USER MENU =====")
        print("1. View Movies")
        print("2. Book Ticket")
        print("3. View Bookings")
        print("4. Cancel Booking")
        print("0. Logout")

        choice = input("Enter your choice: ")

        if choice == '1':
            view_movies()
        elif choice == '2':
            book_ticket()
        elif choice == '3':
            view_bookings()
        elif choice == '4':
            cancel_booking()
        elif choice == '0':
            print("User logged out.\n")
            break
        else:
            print("Invalid choice. Please try again.\n")
        
            
def add_movie():
    try:
        name = input("Enter movie name: ")
        time = input("Enter show time (e.g., 7:30 PM): ")
        price = float(input("Enter ticket price: "))
        con =connect(host="localhost",user="root",password="accord",database="cinema_db")
        q ="INSERT INTO movies (movie_name, show_time, ticket_price) VALUES (%s, %s, %s)"
        cur =con.cursor()
        res =cur.execute(q,(name, time, price))
        con.commit()
        print("Movies Added..."if(res>0)else"Movies not Added...")
        con.close()
    except Exception as e:
        print(e)

def update_movie():
    try:
        movie_id = input("Enter Movie ID to update: ")     
        con =connect(host="localhost",user="root",password="accord",database="cinema_db")
        cur =con.cursor()
        
        # Check if movie exists
        q="SELECT * FROM movies WHERE movie_id = %s"
        cur.execute(q,(movie_id,)) 
        movie = cur.fetchone()
        if not movie:
            print("Invalid Movie ID! No movie found with that ID.\n")
            return
        
        print("\n1. Update Movie Name")
        print("2. Update Show Time")
        print("3. Update Ticket Price")
        ch = input("Enter your choice: ")

        if ch == "1":
            new_name = input("Enter new movie name: ")
            q="UPDATE movies SET movie_name=%s WHERE movie_id=%s"
            cur.execute(q,(new_name, movie_id))
        elif ch == "2":
            new_time = input("Enter new show time: ")
            q="UPDATE movies SET show_time=%s WHERE movie_id=%s"
            cur.execute(q,(new_time, movie_id))
        elif ch == "3":
            new_price = float(input("Enter new ticket price: "))
            q="UPDATE movies SET ticket_price=%s WHERE movie_id=%s"
            cur.execute(q,(new_price, movie_id))
        else:
            print("Invalid choice.")
            return

        con.commit()
        print("Movie details updated successfully!\n")
        con.close()
    except Exception as e:
        print(e)

def delete_movie():
    try:
        movie_id = input("Enter Movie ID to delete: ")
        con =connect(host="localhost",user="root",password="accord",database="cinema_db")
        q ="DELETE FROM movies WHERE movie_id=%s"
        cur =con.cursor()
        res=cur.execute(q,(movie_id,))
        con.commit()
        print("Movie deleted successfully!"if(res>0)else"Invalid Movie ID")
        con.close()
    except Exception as e:
        print(e) 

def view_movies():
    try:
        con =connect(host="localhost",user="root",password="accord",database="cinema_db")
        q ="SELECT * FROM movies"
        cur =con.cursor()
        cur.execute(q)
        data=cur.fetchall()
        headers=["movie_id", "movie_name", "show_time", " ticket_price","available_seats"]
        print(tabulate(data, headers=headers, tablefmt="grid"))
        con.close()
    except Exception as e:
        print(e)  

"""def reset_movie_table_keep_data():
    try:
        con =connect(host="localhost",user="root",password="accord",database="cinema_db")
        cur = con.cursor()
        # Reset IDs while keeping data
        cur.execute("SET @count = 0;")
        cur.execute("UPDATE movies SET movie_id = (@count := @count + 1);")
        cur.execute("ALTER TABLE movies AUTO_INCREMENT = 1;")
        con.commit()
        print("Movie IDs have been renumbered starting from 1.")
    except Exception as e:
        print(e)
        con.close() """  

# ===============================
# BOOKING MODULE
# ===============================

def book_ticket():
    try:
        view_movies()    #  Reuse your function
        con =connect(host="localhost",user="root",password="accord",database="cinema_db")
        cur=con.cursor()
        movie_id = int(input("\nEnter Movie ID to book: "))
        q="SELECT * FROM movies WHERE movie_id = %s"
        cur.execute(q,(movie_id,))
        movie = cur.fetchone()
        if not movie:
            print("Invalid Movie ID!")
            con.close()
            return
       
        available_seats = movie[4]
        print(f"Available Seats: {available_seats}")
        seats = int(input("Enter num ber of seats to book: "))
        if seats <= 0:
            print("Invalid seat count.")
            con.close()
            return
        if seats > available_seats:
            print("Not enough seats available!")
            con.close()
            return
        customer_name = input("Enter your name: ")
        total_amount = seats * movie[3]
        booking_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        q="INSERT INTO bookings (movie_id, customer_name, seats, total_amount, booking_date)VALUES (%s, %s, %s, %s, %s)"
        cur.execute(q,(movie_id, customer_name, seats, total_amount, booking_date))
        q="UPDATE movies SET available_seats = available_seats - %s WHERE movie_id = %s"
        cur.execute(q,(seats, movie_id))
        con.commit()
        print(f"Booking successful! Total Amount: ₹{total_amount}")
        con.close()
    except Exception as e:
        print(e)       
        
def view_bookings():
    try:
        con =connect(host="localhost",user="root",password="accord",database="cinema_db")
        cur=con.cursor()
        q="SELECT b.booking_id, m.movie_name, b.customer_name, b.seats, b.total_amount, b.booking_date FROM bookings b JOIN movies m ON b.movie_id = m.movie_id"
        cur.execute(q)
        bookings = cur.fetchall()
        if not bookings:
            print("\nNo bookings found.")
        else:
            headers=["booking_id", "movie_name", "customer_name", " seats","total_amount","booking_date"]
            print(tabulate(bookings, headers=headers, tablefmt="grid"))
        con.close()
    except Exception as e:
        print(e)
        
def cancel_booking():
    try:
        booking_id = int(input("Enter Booking ID to cancel: "))
        con =connect(host="localhost",user="root",password="accord",database="cinema_db")
        cur=con.cursor()
        q="SELECT movie_id, seats FROM bookings WHERE booking_id = %s"
        cur.execute(q,(booking_id,))
        booking = cur.fetchone()
        if not booking:
            print("Invalid Booking ID!")
            con.close()
            return
        movie_id,seats = booking
        q="DELETE FROM bookings WHERE booking_id = %s"
        cur.execute(q,(booking_id,))
        q="UPDATE movies SET available_seats = available_seats + %s WHERE movie_id = %s"
        cur.execute(q,(seats, movie_id))
        con.commit()
        print("Booking cancelled successfully!")
        con.close()
    except Exception as e:
        print(e)  
        

while True:
    print("\n===== WELCOME TO CINEMA BOOKING SYSTEM =====")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    ch = input("Enter your choice: ")

    if ch == '1':
        register()
    elif ch == '2':
        login()
    elif ch == '3':
        print("Thank you! Exiting...")
        break
    else:
        print("Invalid choice. Try again.\n")
