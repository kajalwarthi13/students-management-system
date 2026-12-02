from flask import Flask,render_template,request,redirect,flash
from flask_mysqldb import MySQL

#configuration MySQL and Flask 

# create instance of Flask
app = Flask(__name__)

app.config['SECRET_KEY']="Kajal123"

app.config['MYSQL_DB']='stdb'
app.config['MYSQL_USER']="root"
app.config['MYSQL_PASSWORD']="chanDraKala@05"
app.config['MYSQL_HOST']="localhost"
app.config["MYSQL_PORT"]=3306

# Connection with MYSQL

#Create instance for MYSQL

mysql=MySQL(app)


@app.route("/")
def index():
    return render_template("index.html")

#To Add Student Record
@app.route("/add")
def add_Student():
    return render_template("add.html")
    

# To View Student Record
@app.route("/view")
def view_Student():
    cursor=mysql.connection.cursor()
    cursor.execute("select * from student")
    student=cursor.fetchall()
    print(student)  #((101, 'kajal', 50, 'nagpur'), (102, 'Harshal', 80, 'pune'), (103, 'Yash', 90, 'Nashik'))
    mysql.connection.commit()
    return render_template("view.html",student=student)


#Delete a student
@app.route("/delete/<int:sid>")
def delete_Student(sid):
    cursor=mysql.connection.cursor()
    cursor.execute("delete from student where sid=%s",(sid,))
    mysql.connection.commit()
    return redirect("/view")

#Edit a Student
@app.route("/edit/<int:sid>") #edit/101
def edit_Student(sid):
    cursor=mysql.connection.cursor()
    cursor.execute("select * from student where sid=%s",(sid,))
    student=cursor.fetchone()
    return render_template("edit.html",student=student)    

#To save a Data
@app.route("/save", methods=['POST','GET'])
def saveData():
    if request.method =='POST':
        print(request.form)
        sid=request.form['sid']
        sname=request.form['sname']
        smark=request.form['smark']
        saddr=request.form['saddr']

        # Connect with Mysql
        cursor=mysql.connection.cursor()
        try:

            #cursor.execute("python_sql_Query ",tuple)

            cursor.execute("insert into student(sid,sname,smark,saddr) values(%s,%s,%s,%s)",(sid,sname,smark,saddr))

            mysql.connection.commit()

        except Exception as e:
            flash("Student ID already exits ")
            return redirect("/add")

        #insert into student(sid,sname,smark,saddr) values(101,kajal,50,Nagpur)

        return redirect("/")



        #To Update a Data
@app.route("/update/<int:sid>", methods=['POST','GET'])
def updateData(sid):
    if request.method =='POST':
        print(request.form)
        sid=request.form['sid']
        sname=request.form['sname']
        smark=request.form['smark']
        saddr=request.form['saddr']

        # Connect with Mysql
        cursor=mysql.connection.cursor()

        #cursor.execute("python_sql_Query ",tuple)

        cursor.execute("update student set sname=%s ,smark=%s, saddr=%s where sid=%s",(sname,smark,saddr,sid))

        mysql.connection.commit()

    return redirect("/view")







if __name__ == '__main__':  #__main__ == __main__  
    app.run(debug=True,port=5000)
