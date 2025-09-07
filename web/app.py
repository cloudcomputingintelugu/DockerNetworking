from flask import Flask
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

def check_db_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            port=3306,          # Docker service/container name
            user="root",
            password="root",
            database="digital_library"
        )
        if conn.is_connected():
            return True
    except Error as e:
        print("DB connection error:", e)
        return False
    return False

@app.route("/")
def home():
    if check_db_connection():
        status = "<span style='color:green;'>Connected ✅</span>"
    else:
        status = "<span style='color:red;'>Not Connected ❌</span>"

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Flask + MySQL</title>
    </head>
    <body style="font-family: Arial; text-align:center; margin-top:50px;">
        <h1>Python Flask App</h1>
        <h2>Database Status: {status}</h2>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
