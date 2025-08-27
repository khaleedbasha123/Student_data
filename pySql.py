import sqlite3

# Use 'with' to connect to the database (or create one) and automatically close it when done
with sqlite3.connect('my_database.db') as connection:

    # Create a cursor object to interact with the database
    cursor = connection.cursor()

    print("Database created and connected successfully")

    # CREATING a STUDENT TABLE

    table_query = '''
    CREATE TABLE IF NOT EXISTS Students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        email TEXT);
    '''

    # EXECUTING THE SQL COMMAND

    cursor.execute(table_query)

    # print the confirmation message
    print("TABLE created successfully")

    # There are two ways to insert Data into the TABLE. Lets insert a Single Student Data
    # This way is not secure 
    # INSERT INTO STUDENTS (name, age, email)
    # VALUES ('Student 1', 22, Student@college.ac.in);

    # This way is PARAMETERIZED Queries which helps Prevents In SQL Injections

    insert_data = '''
        INSERT INTO Students(name, age, email)
        VALUES (?, ?, ?);'''
    
    student_data = ('student 1', 22, 'student1@college.ac.in')

    # EXECUTING THE SQL QUERY
    cursor.execute(insert_data, student_data)

    connection.commit()

    # No need to call connection.close(); it's done automatically!