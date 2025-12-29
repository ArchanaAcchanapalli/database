import mysql.connector
from mysql.connector import Error
def create_connection(host,user,password,database=None):
    try:
        conn=mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            auth_plugin="mysql_native_password",
            use_pure=True,
            connection_timeout=5
        )
        if conn.is_connected():
            print("Connected to MySQL")
            return conn
    except Error as e:
        print("Connection Error:",e)
    return None
def create_database(conn):
    cursor=conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS SchoolDB")
    print("Database ready")
def create_tables(conn):
    """
    Creates Students and Classes tables with a foreign key. 
    """
    cursor=conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Students(
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            age INT,
            grade VARCHAR(10)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Classes(
            class_id INT AUTO_INCREMENT PRIMARY KEY,
            student_id INT,
            subject VARCHAR(50),
            score INT,
            FOREIGN KEY(student_id) REFERENCES Students(id)
        )
    """)
    print("Tables ready")
def reset_tables(conn):
    """
    Deletes all records and resets AUTO_INCREMENT values
    """
    cursor=conn.cursor()
    cursor.execute("SET FOREIGN_KEY_CHECKS=0")
    cursor.execute("TRUNCATE TABLE Classes")
    cursor.execute("TRUNCATE TABLE Students")
    cursor.execute("SET FOREIGN_KEY_CHECKS=1")
    conn.commit()
    print("Tables cleaned & auto-increment reset")
def insert_data(conn):
    cursor=conn.cursor()
    students=[
        ("Archana",21,"5th"),
        ("Chandana",20,"8th"),
        ("Deepthi",22,"7th"),
        ("Pavi",21,"5th")
    ]
    cursor.executemany(
        "INSERT INTO STUDENTS(name,age,grade) VALUES (%s,%s,%s)",
        students
    )
    cursor.execute("SELECT id,name FROM Students")
    student_ids={name:sid for sid,name in cursor.fetchall()}
    classes=[
        (student_ids["Archana"],"Math",85),
        (student_ids["Archana"],"Science",90),
        (student_ids["Chandana"],"Math",78),
        (student_ids["Chandana"],"Science",82),
        (student_ids["Deepthi"],"Math",92),
        (student_ids["Pavi"],"Math",88)
    ]
    cursor.executemany(
        "INSERT INTO Classes(student_id,subject,score) VALUES (%s,%s,%s)",
        classes
    )
    conn.commit()
    print("sample data inserted safely")
def display_data(conn):
    cursor=conn.cursor()
    print("\n --students---")
    cursor.execute("SELECT *FROM STUDENTS")
    for row in cursor.fetchall():
        print(row)
    print("\n -- Student Scores (JOIN)--")
    cursor.execute("""
       SELECT s.name,c.subject,c.score
       fROM Students s
       JOIN Classes c ON s.id=c.student_id
    """)
    for row in cursor.fetchall():
        print(row)

def update_and_delete(conn):
    cursor=conn.cursor()
    # Update Archana's grade
    cursor.execute(
        "UPDATE Students SET grade=%s WHERE name=%s",
        ("9th","Archana")
    )
    # Delete Chandana's class records first (child table)
    cursor.execute("""
        DELETE FROM Classes
        WHERE student_id IN(
            SELECT id FROM Students WHERE name=%s
        )
    """,("Chandana",))
    # Delete chandana from students table(Parent table)
    cursor.execute(
        "DELETE FROM Students Where name=%s",
        ("Chandana",)
    )
    conn.commit()
    print("Update & delete completed safely")

# MAIN PROGRAM EXECUTION
if __name__=="__main__":
    print("\n=== PYTHON DBMS PROGRAM STARTED ===\n")
    server=create_connection("localhost","root","archana@03")
    create_database(server)
    server.close()
    db=create_connection("localhost","root","archana@03","schooldb")
    create_tables(db)
    reset_tables(db)
    insert_data(db)
    display_data(db)
    db.close()
    print("\n == PROGRAM COMPLETED SUCCESSFULLY ==")
