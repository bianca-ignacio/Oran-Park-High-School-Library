import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

def GetDB():

    # Connect to the database and return the connection object
    db = sqlite3.connect(".database/gtg.db")
    db.row_factory = sqlite3.Row

    return db

def CheckLogin(username, password):

    db = GetDB()

    # Ask the database for a single user matching the provided name
    user = db.execute("SELECT * FROM Users WHERE username=? COLLATE NOCASE", (username,)).fetchone()

    # Do they exist?
    if user is not None:
        # OK they exist, is their password correct
        if check_password_hash(user['password'], password):
            # They got it right, return their details 
            return user
        
    # If we get here, the username or password failed.
    return None

def RegisterUser(email, username, password):

    # Check if they gave us an email, username and password
    if email is None or username is None or password is None:
        return False

    # Email must be a NSW Education email
    if not email.endswith("@education.nsw.gov.au"):
        return False

    # Attempt to add them to the database
    db = GetDB()
    hash = generate_password_hash(password)

    try:
        db.execute(
            "INSERT INTO Users(email, username, password) VALUES(?, ?, ?)",
            (email, username, hash)
        )
        db.commit()
        return True

    except Exception as e:
        print("Registration error:", e)
        return False
    
def get_room_week(room_id, start_date, end_date):
    db = GetDB()
    cursor = db.cursor()

    cursor.execute("""
        SELECT book_date, time_slot, user_id
        FROM RoomBooking
        WHERE room_id = ?
          AND book_date BETWEEN ? AND ?
        ORDER BY book_date, time_slot
    """, (room_id, start_date, end_date))

    rows = cursor.fetchall()
    db.close()
    return rows

def get_booking(room_id, date, slot):
    db = GetDB()
    cursor = db.cursor()

    cursor.execute("""
        SELECT room_id, user_id, book_date, time_slot
        FROM RoomBooking
        WHERE room_id = ? AND book_date = ? AND time_slot = ?
    """, (room_id, date, slot))

    row = cursor.fetchone()
    db.close()
    return row

def update_booking(room_id, date, slot, user_id):
    db = GetDB()
    cursor = db.cursor()

    cursor.execute("""
        UPDATE RoomBooking
        SET user_id = ?
        WHERE room_id = ? AND book_date = ? AND time_slot = ?
    """, (user_id, room_id, date, slot))

    if cursor.rowcount == 0:
        cursor.execute("""
            INSERT INTO RoomBooking (room_id, book_date, time_slot, user_id)
            VALUES (?, ?, ?, ?)
        """, (room_id, date, slot, user_id))

    db.commit()
    db.close()

