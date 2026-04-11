from flask import Flask, render_template,request
import sqlite3 
app = Flask(__name__) 
@app.route('/')
def base_page():
    return render_template('my_index.html')
    
@app.route('/index')
def index_1():
    return render_template('my_index.html')  # Fixed: added quotes around 'my_index.html' 
@app.route('/addStudent')
def add_student():
    return render_template('add_student.html') 
@app.route('/saveStudent', methods=['GET','POST']) 
def save_Student(): 
    msg = " "
    if request.method == 'POST':
        
        try:
            
            name = request.form.get('studname')
            address = request.form.get('studaddr')
            City = request.form.get('studcity')
            pin = request.form.get('studpin')
            with sqlite3.connect('myCollege.db') as conn:
                cur = conn.cursor()
                cur.execute("INSERT INTO  student (name,addr,city,pin) values(?,?,?,?)",(name,address,City,pin)) 
                conn.commit() 
                msg = "Student Added Successfully" 
        except: 
            conn.rollback() 
            msg = "Unable to Insert Data"  
    return render_template('sucess.html',msg=msg)    
@app.route('/listStudent')
def list_student():
    conn = sqlite3.connect('myCollege.db')
    conn.row_factory = sqlite3.Row 
    cur = conn.cursor()
    
    cur.execute('select * from student')
    row = cur.fetchall() 
    return render_template('view.html',rows=row) 
@app.route('/deleteInput',methods=['POST','GET'])
def  deleteInput():
    return render_template('deleteInput.html') 
@app.route('/deletStudent',methods=['GET','POST'])
def delet_Student(): 
    stu_name = request.form.get('txtname')
    try:
        with sqlite3.connect('myCollege.db') as conn:
            my_query = " DELETE FROM  student WHERE name='"+stu_name+"'; " 
            conn.execute(my_query)
            conn.commit()
            msg = " Student Record Deleated  Successfully Total changes occured are "+str(conn.total_changes)
            
    except:
        conn.rollback()
        msg = "Sry Record not present in the database"  
    finally:
        conn.close() 
    return render_template('sucess.html',msg=msg)  
@app.route('/UpdateInput')
def Update_Input():
    return render_template('update_input.html') 
@app.route('/UpdateStudent', methods=['GET', 'POST'])
def Update_stu():
    stu_name = request.form.get('txtname')
    stu_city = request.form.get('txtcity')
    try:
        with sqlite3.connect('myCollege.db') as conn: 
            
            my_query = "UPDATE student SET city = ? WHERE name = ?"
            conn.execute(my_query, (stu_city, stu_name))
            conn.commit()
            msg = "Total rows affected are: "+str(conn.total_changes) 
    except Exception as e:
        conn.rollback()
        msg = "Error updating record: " + str(e)
    finally:
        conn.close() 
    return render_template('sucess.html', msg=msg)                       
conn = sqlite3.connect("myCollege.db")
#here myCollege.db is the database name 
#This Starement will create the database so when you run the code database named "database.db" is created 
conn.execute("CREATE TABLE IF NOT EXISTS student (name TEXT, addr TEXT, city TEXT, pin TEXT)") 
cur = conn.cursor()
cur.execute("SELECT count(*) FROM sqlite_master WHERE type='table' AND name='student1'")
if cur.fetchone()[0] == 1:
    print('Table already exists') 
else:
    conn.execute("CREATE TABLE student1 (name TEXT, addr TEXT, city TEXT, pin TEXT)") 
    print('Table Created Successfully')
conn.commit()
conn.close() 

 

if __name__ == "__main__":
    app.run(debug=True) 
    print("http://127.0.0.1:5000/index")