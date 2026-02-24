from flask import Flask, request, jsonify
import mysql.connector

db=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="users"
)
cursor=db.cursor(dictionary=True)
app = Flask(__name__)

@app.route("/api/users",methods=["GET"])
def get_users():    
    cursor.execute("SELECT * FROM user")
    users=cursor.fetchall()
    return jsonify(users)



@app.route("/api/add", methods=["POST"])
def add_user():
    user = request.get_json()

    name = user["name"]
    email = user["email"]

    sql = "INSERT INTO user (name,email) VALUES (%s,%s)"
    val = (name, email)

    cursor.execute(sql, val)
    db.commit()

    return jsonify({"message": "User added successfully"}), 201

if __name__ == "__main__":
    app.run(debug=True)
