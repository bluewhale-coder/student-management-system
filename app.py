from flask import Flask,render_template,request
# from studentmanagement_sql import conn
from flask import redirect
import pymysql
conn=pymysql.connect(
    host="127.0.0.1",
    user="root",
    password="root",
    database="student_db"
)
cursor=conn.cursor()

app=Flask(__name__)
@app.route("/",methods=["GET","POST"])
def home():
    if request.method=="POST":
        id=request.form["id"]
        name=request.form["name"]
        phone=request.form["phone"]
        print(id)
        print(name)
        print(phone)
        cursor = conn.cursor()
        cursor.execute(
            "insert into student(id,name,phone) values(%s,%s,%s)",(id,name,phone)
        )
        conn.commit()
        print("add value in database successfully")
    return render_template("index.html")
@app.route("/students")
def students():
    cursor=conn.cursor()
    cursor.execute(
        "select*from student"
    )
    rows=cursor.fetchall()
    # conn.commit()
    return render_template("students.html",rows=rows)
@app.route("/delete/<int:id>")
def delete(id):
    cursor=conn.cursor()
    cursor.execute(
        "delete from student where id=%s",(id,)
    )
    conn.commit()
    return redirect("/students")
@app.route("/edit/<int:id>",methods=["GET","POST"])
def edit(id):
    cursor = conn.cursor()
    if request.method=="POST":
        name = request.form["name"]
        phone = request.form["phone"]

        cursor.execute(
            "update student set  name=%s,phone=%s where id=%s", (name, phone, id)
        )
        conn.commit()
        return redirect("/students")

    cursor.execute(
        "select*from student where id=%s", (id,)
    )
    student=cursor.fetchone()
    return render_template("edit.html" ,student=student)

app.run(debug=True)