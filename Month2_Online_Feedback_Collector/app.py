from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, Response, session
import sqlite3, csv, io, os
from functools import wraps
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-key")
DATABASE = os.environ.get("DATABASE", "database.db")

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""CREATE TABLE IF NOT EXISTS Feedback(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        rating INTEGER NOT NULL CHECK(rating BETWEEN 1 AND 5),
        comments TEXT NOT NULL,
        date_submitted TEXT NOT NULL)""")
    conn.commit(); conn.close()

def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get("admin"):
            flash("Please log in as admin.", "error")
            return redirect(url_for("admin_login"))
        return fn(*args, **kwargs)
    return wrapper

@app.get("/")
def index(): return render_template("index.html")

@app.post("/submit-feedback")
def submit_feedback():
    name, email, comments = [request.form.get(x, "").strip() for x in ("name","email","comments")]
    try: rating = int(request.form.get("rating", 0))
    except ValueError: rating = 0
    if not name or not email or not comments or rating not in range(1,6):
        flash("Please complete all fields and choose a rating from 1 to 5.", "error")
        return redirect(url_for("index"))
    conn = get_db()
    conn.execute("INSERT INTO Feedback(name,email,rating,comments,date_submitted) VALUES(?,?,?,?,?)",
                 (name,email,rating,comments,datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit(); conn.close()
    flash("Thank you! Your feedback was submitted.", "success")
    return redirect(url_for("index"))

@app.route("/admin-login", methods=["GET","POST"])
def admin_login():
    if request.method == "POST":
        if request.form.get("username") == "admin" and request.form.get("password") == "admin123":
            session["admin"] = True
            return redirect(url_for("admin_dashboard"))
        flash("Invalid username or password.", "error")
    return render_template("login.html")

@app.get("/admin-logout")
def admin_logout(): session.clear(); return redirect(url_for("admin_login"))

@app.get("/admin-dashboard")
@admin_required
def admin_dashboard():
    conn = get_db()
    feedback = conn.execute("SELECT * FROM Feedback ORDER BY id DESC").fetchall()
    total = conn.execute("SELECT COUNT(*) c FROM Feedback").fetchone()["c"]
    avg = conn.execute("SELECT AVG(rating) a FROM Feedback").fetchone()["a"] or 0
    counts = {str(i): 0 for i in range(1,6)}
    for r in conn.execute("SELECT rating, COUNT(*) c FROM Feedback GROUP BY rating"):
        counts[str(r["rating"])] = r["c"]
    conn.close()
    return render_template("admin.html", feedback=feedback, total=total,
                           average=round(avg,2), rating_counts=counts)

@app.get("/export-csv")
@admin_required
def export_csv():
    conn=get_db(); rows=conn.execute("SELECT * FROM Feedback ORDER BY id DESC").fetchall(); conn.close()
    out=io.StringIO(); w=csv.writer(out); w.writerow(["id","name","email","rating","comments","date_submitted"])
    w.writerows([tuple(r) for r in rows])
    return Response(out.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition":"attachment; filename=feedback.csv"})

@app.route("/api/feedback", methods=["GET","POST"])
def api_feedback():
    if request.method == "GET":
        if not session.get("admin"): return jsonify({"error":"Admin authentication required"}),401
        conn=get_db(); rows=conn.execute("SELECT * FROM Feedback ORDER BY id DESC").fetchall(); conn.close()
        return jsonify([dict(r) for r in rows])
    data=request.get_json(silent=True) or {}
    name,email,comments = [str(data.get(x,"")).strip() for x in ("name","email","comments")]
    try: rating=int(data.get("rating",0))
    except: rating=0
    if not name or not email or not comments or rating not in range(1,6):
        return jsonify({"error":"Invalid feedback data"}),400
    conn=get_db(); cur=conn.execute("INSERT INTO Feedback(name,email,rating,comments,date_submitted) VALUES(?,?,?,?,?)",
                                      (name,email,rating,comments,datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit(); conn.close()
    return jsonify({"message":"Feedback submitted","id":cur.lastrowid}),201

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
