from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3, os
from functools import wraps
from datetime import date, timedelta

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-before-deployment")
DB = os.environ.get("DATABASE_PATH", "members.db")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "change-me")

def db():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with db() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            member_code TEXT UNIQUE,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            address TEXT,
            joined_on TEXT NOT NULL,
            valid_till TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Active'
        )""")

def admin_required(fn):
    @wraps(fn)
    def wrapped(*args, **kwargs):
        if not session.get("admin"):
            return redirect(url_for("login"))
        return fn(*args, **kwargs)
    return wrapped

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/join", methods=["POST"])
def join():
    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()
    address = request.form.get("address", "").strip()
    if not name or not phone:
        flash("Name and mobile number are required.")
        return redirect(url_for("home"))
    today = date.today()
    valid_till = today + timedelta(days=365)
    with db() as con:
        cur = con.execute(
            "INSERT INTO members(name, phone, address, joined_on, valid_till) VALUES(?,?,?,?,?)",
            (name, phone, address, today.isoformat(), valid_till.isoformat())
        )
        mid = cur.lastrowid
        code = f"NM{mid:04d}"
        con.execute("UPDATE members SET member_code=? WHERE id=?", (code, mid))
    return render_template("success.html", name=name, code=code,
                           joined=today.strftime("%d-%m-%Y"),
                           valid=valid_till.strftime("%d-%m-%Y"))

@app.route("/admin/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form.get("password") == ADMIN_PASSWORD:
            session["admin"] = True
            return redirect(url_for("dashboard"))
        flash("Incorrect admin password.")
    return render_template("login.html")

@app.route("/admin/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

@app.route("/admin")
@admin_required
def dashboard():
    with db() as con:
        members = con.execute("SELECT * FROM members ORDER BY id DESC").fetchall()
    return render_template("dashboard.html", members=members, count=len(members))

@app.route("/admin/member/<int:member_id>/status", methods=["POST"])
@admin_required
def status(member_id):
    new_status = request.form.get("status", "Active")
    if new_status not in ("Active", "Inactive"):
        new_status = "Active"
    with db() as con:
        con.execute("UPDATE members SET status=? WHERE id=?", (new_status, member_id))
    return redirect(url_for("dashboard"))

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
