import mysql.connector

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Nishant@0511",
        database="cyber_fraud"
    )

    if db.is_connected():
        print("✅ MySQL Database Connected Successfully!")

    db.close()

except mysql.connector.Error as e:
    print("❌ MySQL Connection Failed!")
    print(e)