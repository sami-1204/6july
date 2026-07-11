import mysql.connector as x

def get_connection():
    conn = x.connect(
        host = "localhost",
        username = "root",
        password = "samuu@124",
        database = "sms_linkcode"
        )
    print("databse connected!")
    return conn
get_connection()