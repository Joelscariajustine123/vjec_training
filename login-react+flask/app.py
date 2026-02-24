from flask import Flask, request, jsonify, session, redirect, url_for
import mysql.connector
from flask_cors import CORS

app=Flask(__name__)
CORS(app, supports_credentials=True)

app.secret_key = "trialpoints123"

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=False
)

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="trial_user"
    )

# Home Page

@app.route("/")
def index():
    return "Flask app is running"

# Register

@app.route("/register", methods=["POST"])
def register():
    data=request.json
    name=data["name"]
    password=data["password"]

    db=get_db()
    cursor=db.cursor()
    cursor.execute("INSERT INTO users (name,password) VALUES (%s,%s)",(name,password))
    db.commit()
    cursor.close()
    db.close()
    return jsonify({"message":"User registered successfully"}), 201


# Login

@app.route("/login", methods=["POST"])
def login():
    print("Hited get data")
    data=request.json
    name=data["name"]
    password=data["password"]

    db=get_db()
    cursor=db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE name=%s AND password=%s",(name,password))
    user=cursor.fetchone()
    cursor.close()
    db.close()
    print("DATA RECEIVED:", data)
    print("NAME:", name)
    print("PASSWORD:", password)
    if user:
        session["user"]=user["name"]
        session["password"]=user["password"]
        print("SESSION SET:", session) 
        return jsonify({"message":"Login successful"})
    else:
        return jsonify({"message":"Invalid credentials"}),401

# Home Page

@app.route("/home")
def home():
    print("hitted")
    if "user" in session:
        return jsonify({"message":"Welcome " + session["user"]})
    else:
        return jsonify({"message":"Please login"}),401

# Logout

@app.route("/logout")
def logout():
    session.pop("user",None)
    return jsonify({"message":"Logout successful"})


@app.route("/api/users")
def users():
    db=get_db()
    cursor=db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users")
    users=cursor.fetchall()
    cursor.close()
    db.close()
    return jsonify(users)   
app.run(debug=True, host="localhost")