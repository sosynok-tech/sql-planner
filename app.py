# from flask import Flask,request,render_template_string
# app = Flask(name)
# @app.route('/form',methods=['GET','POST'])
# def form():
#     if request.method=="POST":
#         name=request.form.get('name')
#         return render_template_string(f"<h1>Hello {name}!</h1>")
#     return '''
# <form method="POST">
#     <input type="text" name="name" placeholder="Enter your name">
#     <input type="submit" value="Submit">
# </form>
# '''
# if name == 'main':
#     app.run(debug=True)

# from flask import Flask,request,render_template
# app = Flask(name)
# tasks = []
# @app.route('/', methods=['GET', 'POST'])
# def index():
#     if request.method == 'POST':
#         task = request.form.get('task')
#         if task:
#             tasks.append(task)
#     return render_template('index.html', tasks=tasks)
# if name == 'main':
#     app.run(debug=True)


from flask import Flask, render_template, request, redirect
import sqlite3
app = Flask(__name__)
def get_db():
    return sqlite3.connect("events.db")
def create_table():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            date TEXT,
            time TEXT,
            priority TEXT
        )
    """)
    conn.commit()
    conn.close()
create_table()
@app.route("/", methods=["GET", "POST"])
def index():
    conn = get_db()
    cur = conn.cursor()

    if request.method == "POST":
        title = request.form.get("title")
        date = request.form.get("date")
        time = request.form.get("time")
        priority = request.form.get("priority")

        if title:
            cur.execute(
                "INSERT INTO events (title, date, time, priority) VALUES (?, ?, ?, ?)",
                (title, date, time, priority)
            )
            conn.commit()
        return redirect("/")
    cur.execute("SELECT * FROM events")
    events = cur.fetchall()
    conn.close()
    return render_template("index.html", events=events)
@app.route("/delete/<int:event_id>")
def delete(event_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM events WHERE id = ?", (event_id,))
    conn.commit()
    conn.close()
    return redirect("/")
if __name__== "main":
    app.run(debug=True)