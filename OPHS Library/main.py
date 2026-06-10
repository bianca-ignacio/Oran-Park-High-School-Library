from flask import Flask, render_template, request, session, redirect, flash
from datetime import date, timedelta
import db

app = Flask(__name__)
app.secret_key = "gtg"


# -----------------------------
# HOME PAGE
# -----------------------------
@app.route("/")
def Home():
    if "username" not in session:
        flash("You must be logged in to access this page", "error")
        return redirect("/login")
    return render_template("home.html")


# -----------------------------
# LOGIN
# -----------------------------
@app.route("/login", methods=["GET", "POST"])
def Login():
    if request.method == "POST":
        username = request.form['username']
        password = request.form['password']

        user = db.CheckLogin(username, password)
        if user:
            session['id'] = user['id']
            session['username'] = user['username']
            return redirect("/")
        else:
            flash("Invalid username or password")
    return render_template("login.html")


# -----------------------------
# LOGOUT
# -----------------------------
@app.route("/logout")
def Logout():
    session.clear()
    return redirect("/")


# -----------------------------
# REGISTER
# -----------------------------
@app.route("/register", methods=["GET", "POST"])
def Register():
    if request.method == "POST":
        email = request.form['email']
        username = request.form['username']
        password = request.form['password']

        if not email.endswith("@education.nsw.gov.au"):
            flash("You must use your @education.nsw.gov.au email", "error")
            return redirect("/register")

        if db.RegisterUser(email, username, password):
            return redirect("/login")
        else:
            flash("Email or username already exists", "error")

    return render_template("register.html")

# -----------------------------
# SEMINAR 4 DEFAULT 
# -----------------------------
@app.route("/seminar4")
def seminar4_default():
    today = date.today()
    monday = today - timedelta(days=today.weekday())
    return redirect(f"/seminar4/{monday.year}/{monday.month}/{monday.day}")


# -----------------------------
# SEMINAR 4 WEEK VIEW
# -----------------------------
@app.route("/seminar4/<year>/<month>/<day>")
def seminar4(year, month, day):
    room = 1
    page = "seminar4"

    # Correct Monday-locking
    clicked = date(int(year), int(month), int(day))
    start = clicked - timedelta(days=clicked.weekday())
    end = start + timedelta(days=4)

    rows = db.get_room_week(room, str(start), str(end))

    time_slots = ["Recess", "Lunch"]
    bookings = {slot: {} for slot in time_slots}

    for book_date, slot, user_id in rows:
        bookings[slot][book_date] = user_id

    days = [start + timedelta(days=i) for i in range(5)]

    prev_week = start - timedelta(days=7)
    next_week = start + timedelta(days=7)

    # -----------------------------
    # TERM + SHIFTED WEEK CALCULATION
    # -----------------------------
    term2_start = date(2026, 4, 27)
    term2_week1 = term2_start
    week_shift_date = date(2026, 6, 1)
    term3_start = date(2026, 7, 20)

    if start >= term2_start and start < term3_start:
        term = "Term 2"
        week = ((start - term2_week1).days // 7) + 1

        # Apply your custom shift: Week 7 starts on 1 June
        if start >= week_shift_date:
            week += 1

    elif start >= term3_start:
        term = "Term 3"
        week = ((start - term3_start).days // 7) + 1

    else:
        term = "Unknown"
        week = 0

    return render_template(
        "seminar4.html",
        room=room,
        page=page,
        days=days,
        time_slots=time_slots,
        bookings=bookings,
        prev_week=prev_week,
        next_week=next_week,
        term=term,
        week=week
    )


# -----------------------------
# SEMINAR 5 DEFAULT 
# -----------------------------
@app.route("/seminar5")
def seminar5_default():
    today = date.today()
    monday = today - timedelta(days=today.weekday())
    return redirect(f"/seminar5/{monday.year}/{monday.month}/{monday.day}")

# -----------------------------
# SEMINAR 5 WEEK VIEW
# -----------------------------
@app.route("/seminar5/<year>/<month>/<day>")
def seminar5(year, month, day):
    room = 2
    page = "seminar5"

    clicked = date(int(year), int(month), int(day))
    start = clicked - timedelta(days=clicked.weekday())
    end = start + timedelta(days=4)

    rows = db.get_room_week(room, str(start), str(end))

    time_slots = ["Recess", "Lunch"]
    bookings = {slot: {} for slot in time_slots}

    for book_date, slot, user_id in rows:
        bookings[slot][book_date] = user_id

    days = [start + timedelta(days=i) for i in range(5)]

    prev_week = start - timedelta(days=7)
    next_week = start + timedelta(days=7)

    # -----------------------------
    # TERM + SHIFTED WEEK CALCULATION
    # -----------------------------
    term2_start = date(2026, 4, 27)
    term2_week1 = term2_start
    week_shift_date = date(2026, 6, 1)
    term3_start = date(2026, 7, 20)

    if start >= term2_start and start < term3_start:
        term = "Term 2"
        week = ((start - term2_week1).days // 7) + 1

        if start >= week_shift_date:
            week += 1

    elif start >= term3_start:
        term = "Term 3"
        week = ((start - term3_start).days // 7) + 1

    else:
        term = "Unknown"
        week = 0

    return render_template(
        "seminar5.html",
        room=room,
        page=page,
        days=days,
        time_slots=time_slots,
        bookings=bookings,
        prev_week=prev_week,
        next_week=next_week,
        term=term,
        week=week
    )


# -----------------------------
# OFFICE DEFAULT 
# -----------------------------
@app.route("/office")
def office_default():
    today = date.today()
    monday = today - timedelta(days=today.weekday())
    return redirect(f"/office/{monday.year}/{monday.month}/{monday.day}")

# -----------------------------
# OFFICE WEEK VIEW
# -----------------------------
@app.route("/office/<year>/<month>/<day>")
def office(year, month, day):
    room = 3
    page = "office"

    clicked = date(int(year), int(month), int(day))
    start = clicked - timedelta(days=clicked.weekday())
    end = start + timedelta(days=4)

    rows = db.get_room_week(room, str(start), str(end))

    time_slots = ["Recess", "Lunch"]
    bookings = {slot: {} for slot in time_slots}

    for book_date, slot, user_id in rows:
        bookings[slot][book_date] = user_id

    days = [start + timedelta(days=i) for i in range(5)]

    prev_week = start - timedelta(days=7)
    next_week = start + timedelta(days=7)

    # -----------------------------
    # TERM + SHIFTED WEEK CALCULATION
    # -----------------------------
    term2_start = date(2026, 4, 27)
    term2_week1 = term2_start
    week_shift_date = date(2026, 6, 1)
    term3_start = date(2026, 7, 20)

    if start >= term2_start and start < term3_start:
        term = "Term 2"
        week = ((start - term2_week1).days // 7) + 1

        if start >= week_shift_date:
            week += 1

    elif start >= term3_start:
        term = "Term 3"
        week = ((start - term3_start).days // 7) + 1

    else:
        term = "Unknown"
        week = 0

    return render_template(
        "office.html",
        room=room,
        page=page,
        days=days,
        time_slots=time_slots,
        bookings=bookings,
        prev_week=prev_week,
        next_week=next_week,
        term=term,
        week=week
    )


@app.route("/bookpage/<room>/<date>/<slot>")
def book_page(room, date, slot):
    page = request.args.get("page")

    # Convert room number → room name
    room_names = {
        "1": "Seminar 4",
        "2": "Seminar 5",
        "3": "Office"
    }

    room_name = room_names.get(room, f"Room {room}")

    return render_template(
        "book_page.html",
        room=room,
        room_name=room_name,
        date=date,
        slot=slot,
        page=page
    )


@app.route("/confirm_booking", methods=["POST"])
def confirm_booking():
    room = request.form["room"]
    date = request.form["date"]
    slot = request.form["slot"]
    page = request.form["page"]
    user_id = session.get("id", 0)

    db.update_booking(room, date, slot, user_id)

    year, month, day = date.split("-")

    return redirect(f"/{page}/{year}/{month}/{day}")
print("DEBUG DATE:", date)



# -----------------------------
# RUN APP
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True, port=5000)
