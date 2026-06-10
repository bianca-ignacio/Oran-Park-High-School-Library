import sqlite3
from datetime import date, timedelta

# Connect to your database file
db = sqlite3.connect(".database/gtg.db")   # <-- change if your DB has a different name
cursor = db.cursor()

start = date(2020, 6, 1)
end = date(2020, 12, 18)

rooms = {
    1: "Seminar 4",
    2: "Seminar 5",
    3: "Office"
}

time_slots = ["Recess", "Lunch"]

user_id = 0  # 0 means the room is unbooked

current = start

while current <= end:
    if current.weekday() < 5:  # Monday–Friday only
        for room_id in rooms:
            for slot in time_slots:
                try:
                    cursor.execute(
                        "INSERT INTO RoomBooking (room_id, user_id, book_date, time_slot) "
                        "VALUES (?, ?, ?, ?)",
                        (room_id, user_id, str(current), slot)
                    )
                except sqlite3.IntegrityError:
                    # Skip duplicates if they already exist
                    pass
    current += timedelta(days=1)

db.commit()
db.close()

print("Finished inserting all unbooked slots.")
