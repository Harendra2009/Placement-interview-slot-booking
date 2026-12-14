
import sqlite3

def connect():
    return sqlite3.connect("placement.db")

def create_table():
    con = connect()
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS bookings(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id TEXT,
        company TEXT,
        date TEXT,
        time TEXT,
        UNIQUE(date, time)
    )
    """)

    con.commit()
    con.close()


def show_slots():
    slots = ["10:00 AM", "11:00 AM",
             "12:00 PM", "02:00 PM"]

    con = connect()
    cur = con.cursor()

    print("Enter interview date (YYYY-MM-DD):")
    date = input()

    cur.execute(
        "SELECT time FROM bookings WHERE date=?",
        (date,)
    )

    booked = [row[0] for row in cur.fetchall()]
    con.close()

    print("\nAvailable Slots:")
    for slot in slots:
        if slot not in booked:
            print(slot)


def book_slot():
    student = input("Enter Roll Number: ")
    company = input("Enter Company Name: ")
    date = input("Enter Date (YYYY-MM-DD): ")
    time = input("Enter Time: ")

    con = connect()
    cur = con.cursor()

    try:
        cur.execute("""
        INSERT INTO bookings
        (student_id, company, date, time)
        VALUES (?, ?, ?, ?)
        """, (student, company, date, time))

        con.commit()
        print("Booking Successful!")

    except sqlite3.IntegrityError:
        print("Sorry! This slot is already booked.")

    finally:
        con.close()


def my_bookings():
    student = input("Enter Roll Number: ")

    con = connect()
    cur = con.cursor()

    cur.execute("""
    SELECT company, date, time
    FROM bookings WHERE student_id=?
    """, (student,))

    records = cur.fetchall()

    if records:
        print("\nYour Bookings:")
        for row in records:
            print(row)
    else:
        print("No bookings found.")

    con.close()