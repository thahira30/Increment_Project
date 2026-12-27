
from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# MySQL database connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Thahira#30",
        database="calculator_db"
    )

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Increment operation
@app.route("/increment", methods=["POST"])
def increment():
    try:
        num = int(request.form["num"])

        # Increment the number
        result = num + 1

        # Store the result in MySQL
        db = get_db_connection()
        cursor = db.cursor()

        sql = "INSERT INTO increment (num, result) VALUES (%s, %s)"
        cursor.execute(sql, (num, result))

        db.commit()
        cursor.close()
        db.close()

        return render_template(
            "index.html",
            result=result,
            num=num
        )

    except ValueError:
        return render_template(
            "index.html",
            error="Please enter a valid whole number."
        )

    except mysql.connector.Error:
        return "Database connection error. Check MySQL and your password.", 500

if __name__ == "__main__":
    app.run(debug=True)
