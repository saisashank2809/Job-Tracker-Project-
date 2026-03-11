from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

@app.route("/")
def index():
    conn = sqlite3.connect("jobs.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM applications")
    jobs = cursor.fetchall()

    conn.close()

    return render_template("index.html", jobs=jobs)


@app.route("/add", methods=["POST"])
def add_job():

    company = request.form["company"]
    role = request.form["role"]
    date = request.form["date"]
    status = request.form["status"]
    notes = request.form["notes"]

    conn = sqlite3.connect("jobs.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO applications(company, role, date_applied, status, notes) VALUES (?,?,?,?,?)",
        (company, role, date, status, notes)
    )

    conn.commit()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)