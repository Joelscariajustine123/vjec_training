from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector

app = Flask(__name__)
app.secret_key = "secret123"   # required for flash messages

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="vjec_training"
)

cursor = db.cursor()

# HOME PAGE
@app.route('/')
def index():
    return render_template('index.html')


# LOGIN PAGE + LOGIN LOGIC
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == "POST":

        username = request.form['username']
        password = request.form['password']

        sql = "SELECT * FROM users WHERE username=%s AND password=%s"
        val = (username, password)
        cursor.execute(sql, val)

        user = cursor.fetchone()

        if user:
            return redirect(url_for('dashboard'))
        else:
            flash("Invalid username or password")

    return render_template('login.html')


# DASHBOARD PAGE
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')


# REGISTER PAGE + REGISTER LOGIC
@app.route('/register', methods=['GET','POST'])
def register():

    if request.method == "POST":

        username = request.form['username']
        password = request.form['password']

        sql = "INSERT INTO users (username,password) VALUES (%s,%s)"
        val = (username,password)

        cursor.execute(sql,val)
        db.commit()

        flash("Registration successful. Please login.")
        return redirect(url_for('login'))

    return render_template('register.html')


if __name__ == '__main__':
    app.run(debug=True)