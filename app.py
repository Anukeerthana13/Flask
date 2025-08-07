from flask import Flask,render_template,redirect,url_for,request
import sqlite3 as sql
import mysql.connector
from flask_sqlalchemy import SQLAlchemy
app=Flask(__name__)

#route--------------------------------------------------------
# @app.route("/")
# @app.route("/home")
# def home():
#     # return "<h1>welcome to home page</h1>"
#     return render_template("home.html")

# @app.route("/contact")
# def contact():
#     # return "<h1>welcome to contact page</h1>"
#     return render_template("./contact.html")

# @app.route("/account")
# def account():
#     return "<h1>welcome to account page</h1>"

# @app.route("/account/card")
# def card():
#     return "<h1>welcome to card page</h1>"

#redirect() parameter------------------------------------------------------------------------

# @app.route("/login/<name>/<int:age>")
# def login(name,age):
#     #return f"The User Name is {name},And The Age is {age}"
#     if age>=18:
#         # return "<h1>you can login</h1>"
#         # return render_template("/login.html")
#         # return redirect("/register")
#         return redirect(url_for("account"))
    
#     else:
#         return "login failed"
    
# @app.route("/register")
# def register():
#     name="john"
#     return render_template("register.html")

# @app.route("/variable")
# def variable():
#     name="john"
#     return render_template("variable.html",name=name)

# #url buildings(oru value va oru url la erundhu inoru url ku mathuradhu)------------------------------------------------
#Flask Jinja Variables,For loop And if condition---------------------------------------------------

# @app.route("/admin")
# def admin():
#     return "<h1>welcome to admin page</h1>"

# @app.route("/user")
# def user():
#     return "<h1>welcome to user page</h1>"

# @app.route("/manager/<name>")
# def manager(name):
#     return f"<h1>welcome {name} manager </h1>"

# @app.route("/tl")
# def tl():
#     return "<h1>welcome to tl page</h1>"

# @app.route("/input/<roll>/<name>")
# def input(roll,name):
#     if roll=="admin":
#         return redirect(url_for("admin",name=name))
#     elif roll=="user":
#         return redirect(url_for("user",name=name))
#     elif roll=="manager":
#         return redirect(url_for("manager",name=name))
#     elif roll=="tl":
#         return redirect(url_for("tl",name=name))
#     else:
#         return "<h1>enter valid name</h1>"
    
# #flow control
# @app.route("/flow")
# def flow():
#     new={
#      "1":{
#        "name":"Arul",
#         "age":24,
#         "mark":80,
        
#     },
#     "2":{
#         "name":"John",
#         "age":25,
#         "mark":90,
#     }
# }
#     student={
#          "1":{
#             "tamil":80,
#             "english":70,
#             "maths":60,
#             "social":80,
#             "science":80,
#     }
# }
#     return render_template("flow_control.html",new=new,student=student)

#calc problem---------------------------------------------------

# @app.route("/calc/<operation>/<num1>/<num2>")
# def calc(operation,num1,num2):
#     if operation=="add":
#         result = num1+num2
#     elif operation=="sub":
#         result = num1-num2
#     elif operation=="mul":
#         result = num1*num2
#     elif operation=="div":
#         if num2!=0:
#             result = num1/num2
#         else:
#             "cannot be divided by zero"
#     else:
#         return "invalid operation"

#Flask Template Inheritance and Forms and form Validation-------------------------------------------------------------------------

# @app.route("/base")
# def base():
#     return render_template("base.html")
# @app.route("/contact")
# def contact():
#     return render_template("contact.html")
# @app.route("/aboutus")
# def aboutus():
#     return render_template("aboutus.html")
# @app.route("/accounts")
# def accounts():
#     return render_template("accounts.html")

# @app.route("/")
# def form():
#     return render_template("register.html")

# @app.route("/login")
# def register():
#     name=request.form.get("username")
#     password=request.form.get("pass")
#     confirm_password=request.form.get("c_psw")
#     email=request.form.get("email")

#     # if not name or not password or not confirm_password or not email:
#     #     return " ❌ All Values are required"
#     # if len(name)<=3:
#     #     return " ❌ Your Name must be 3 characters"
#     # if len(password)<=3:
#     #     return " ❌ The password is must be 4 values"
#     # if password!=confirm_password:
#     #     return " ❌ The password is mismatch"
#     # if "@" not in email or "." not in email:
#     #     return " ❌ Enter valid email"
#     return render_template("login.html",name=name,password=password)
# @app.route("/end")
# def end():
#     return render_template("home.html")

# @app.route("/")
# def form():
#     return render_template("register.html")

# @app.route("/login",methods=["post"])
# def login():
#     name=request.form.get("username")
#     password=request.form.get("pass")
#     confirm_password=request.form.get("c_psw")
#     email=request.form.get("email")

#     if not name or not password or not confirm_password or not email:
#         return " ❌ All Values are required"
#     if len(name)<=3:
#         return " ❌ Your Name must be 3 characters"
#     if len(password)<=3:
#         return " ❌ The password is must be 4 values"
#     if password!=confirm_password:
#         return " ❌ The password is mismatch"
#     if "@" not in email or "." not in email:
#         return " ❌ Enter valid email"
#     return render_template("login.html",name=name,password=password,confirm_password=confirm_password,email=email)

# @app.route("/home",methods=["post"])
# def home():
#     return render_template("home.html")

#Flask connect with sqlite3  using python-------------------------------------------------------------

# @app.route("/")
# def homes():
#     return render_template("login.html")

# @app.route("/home",methods=["post"])
# def home():
#     name=request.form.get("username")
#     password=request.form.get("password")

#     conn=sql.connect("students_db.db")
#     cur=conn.cursor()#work as intermediate(python query into data )
#     cur.row_factory=sql.Row
#     cur.execute("insert into students(name,password) values(?,?)",(name,password))
#     cur.execute("select * from students")
#     row=cur.fetchall()
#     conn.commit()#save the data
#     conn.close()
#     return render_template("index.html",row=row)


#Crud Application-----------------------------------------------------------------------------------------------------

# @app.route("/")
# def layout():
#     con=sql.connect("student_db.db")
#     con.row_factory=sql.Row
#     cur=con.cursor()
#     cur.execute("select * from student")
#     data=cur.fetchall()
#     con.commit()
#     return render_template("layout_sql.html",data=data)


# @app.route("/get")
# def get():
#     return render_template("add_user.html")
    
    
# @app.route("/add",methods=["POST"])
# def add():
#     if request.method=='POST':
#         name=request.form.get("name")
#         email=request.form.get("email")
    
#         con=sql.connect("student_db.db")
#         con.row_factory=sql.Row
#         cur=con.cursor()
#         cur.execute("insert into student(name,email)values(?,?)",(name,email))
#         con.commit()
#         # con.close()
#         # return render_template("layout_sql.html")
#         return redirect("/")
    
# @app.route("/getedit/<id>",methods=["POST","GET"])
# def getedit(id):
#     # name=request.form.get("name")
#     # email=request.form.get("email")

#     con=sql.connect("student_db.db")
#     con.row_factory=sql.Row
#     cur=con.cursor()
#     cur.execute("select * from student where uid=?",(id,))
#     data=cur.fetchone()
#     con.commit()
#     return render_template("getedit.html",datas=data)
    
# @app.route("/update/<id>",methods=["POST" , "GET"])
# def update(id):
#     name=request.form.get("name")
#     email=request.form.get("email")

#     con=sql.connect("student_db.db")
#     con.row_factory=sql.Row
#     cur=con.cursor()
#     cur.execute("UPDATE STUDENT SET name=? ,email=? where uid=?",(name,email,id))
#     con.commit()

#     return redirect("/")

# @app.route("/delete/<id>")
# def delete(id):
#     name=request.form.get("name")
#     email=request.form.get("email")

#     con=sql.connect("student_db.db")
#     con.row_factory=sql.Row
#     cur=con.cursor()
#     cur.execute("DELETE FROM STUDENT where uid=?",(id,))
#     con.commit()

#     return redirect("/")

# @app.route("/register",methods=["GET","POST"])
# def register():
#     return render_template("register1.html")

# @app.route("/login",methods=["GET","POST"])
# def login():
#     return render_template("login1.html")

# @app.route("/home",methods=["POST"])
# def home():
#     # return "<h1> Welcome your successfully logged in </h1>"
#     return redirect("https://www.amazon.com")

#Flask and MySQL Connection----------------------------------------------------------------------------
#pip install mysql-connector-python

# @app.route("/")
# def home():
#     return "<h1>Welcome</h1>"

# @app.route("/create")
# def create_table():
#     conn=mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="root",
#         database="batch"
#     )
#     cur=conn.cursor()
#     cur.execute("create table if not exists students(Id int primary key auto_increment,Name text,Age int)")
#     conn.commit()
#     conn.close()
#     return "table created successfully"

#Flask and SQL alchemy , authentication, authorisation,session cookies,mvc,mvt--------------------------
#ORM
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db' #Give The location of the database
import os
basedir = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(basedir, "mydata.db")
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False # disabling the warnings

db=SQLAlchemy(app) 

#Initialize the table and column here
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)
    email = db.Column(db.String)

#create the table and column here
with app.app_context():
    db.create_all()
    
    #insert the data here

    user = User(name="new",email="maniii@gmail.com") 
    db.session.add(user)#add the data to table
    db.session.commit()#save the data to table

    #This is for confirmation messgae

    print("Table created and user add successfully...")

    

if __name__=="__main__":
    # app.run()i
    app.run(debug=True)
    # app.run(host='0.0.0.0',port=9000)

#flask framework
#route
#render_template
#redirect
#redirect(url_for)
#variables
#template inheritance
#flow control
#url buildings
#flask database Connection
#create,read,delete,update


