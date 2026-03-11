Step 1 — Install Required Software
1️⃣ Install Python

Check if Python is installed.

Open Command Prompt / Terminal

python --version

If not installed, download from
👉 https://www.python.org/downloads/

During installation check:

✔ Add Python to PATH

2️⃣ Install VS Code (Recommended)

Download:
https://code.visualstudio.com/

Install extensions:

Python

Pylance

Step 2 — Create Project Folder

Create a folder on your desktop.

Example:

JobTrackerProject

Open it in VS Code.

Folder structure we will create:

JobTrackerProject
│
├── app.py
├── jobs.db
├── templates
│      └── index.html
Step 3 — Install Required Python Libraries

Open terminal inside VS Code

Run:

pip install flask

Check installation:

pip list

You should see Flask.

Step 4 — Create the Database

Create a file:

create_db.py

Add this code:

import sqlite3

conn = sqlite3.connect("jobs.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE applications (
id INTEGER PRIMARY KEY AUTOINCREMENT,
company TEXT,
role TEXT,
date_applied TEXT,
status TEXT,
notes TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully")

Run:

python create_db.py

Now you will see

jobs.db

created in your folder.

Step 5 — Create Backend (Flask Server)

Create file:

app.py

Paste this code:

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
Step 6 — Create Frontend Page

Create folder:

templates

Inside create file:

index.html

Paste this code:

<!DOCTYPE html>
<html>
<head>
<title>Job Application Tracker</title>
</head>

<body>

<h1>Job Application Tracker</h1>

<h2>Add Job</h2>

<form action="/add" method="POST">

Company:<br>
<input type="text" name="company"><br><br>

Role:<br>
<input type="text" name="role"><br><br>

Date Applied:<br>
<input type="date" name="date"><br><br>

Status:<br>
<select name="status">
<option>Applied</option>
<option>Interview Scheduled</option>
<option>Technical Round</option>
<option>HR Round</option>
<option>Offer Received</option>
<option>Rejected</option>
</select><br><br>

Notes:<br>
<textarea name="notes"></textarea><br><br>

<button type="submit">Add Application</button>

</form>

<hr>

<h2>Your Applications</h2>

<table border="1">

<tr>
<th>Company</th>
<th>Role</th>
<th>Date</th>
<th>Status</th>
<th>Notes</th>
</tr>

{% for job in jobs %}

<tr>
<td>{{job[1]}}</td>
<td>{{job[2]}}</td>
<td>{{job[3]}}</td>
<td>{{job[4]}}</td>
<td>{{job[5]}}</td>
</tr>

{% endfor %}

</table>

</body>
</html>
Step 7 — Run the Project

In terminal run:

python app.py

You will see:

Running on http://127.0.0.1:5000

Open browser and go to:

http://127.0.0.1:5000

Now your Job Application Tracker will open.

Step 8 — Test the Project

Add example:

Company: Infosys
Role: Software Developer
Date: 2026-03-10
Status: Applied
Notes: Prepare Python and SQL

Click Add Application

It will appear in the table.

Step 9 — What You Just Built

You built:

✔ Backend server (Flask)
✔ Database (SQLite)
✔ Web interface (HTML)
✔ Form submission
✔ Data storage

This is called a CRUD Web Application.
