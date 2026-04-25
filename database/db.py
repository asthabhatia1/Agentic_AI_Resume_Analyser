import pymysql

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",  # XAMPP default = empty
        database="agentic_resume_db",
        port=3306,
        cursorclass=pymysql.cursors.DictCursor
    )