from faker import Faker
import sqlite3

# Initialize Faker
fake = Faker(['en_IN'])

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

    # cursor.execute(table_query)

    # print the confirmation message
    print("TABLE created successfully")

    insert_data = '''
        INSERT INTO Students(name, age, email)
        VALUES (?, ?, ?);'''
    
    # Inserting Multiple Students Data Using 'Faker' as a TUPLE, A list of tuples where each tuple represents one student’s data. 
    student_data = [(fake.name(), fake.random_int(min = 18, max = 25), fake.email()) for _ in range(5)]

    # EXECUTING THE SQL QUERY
    # cursor.executemany(insert_data, student_data)

    #Querying The Data and Fetching  using fetchone(), fetchmany(), fetchall()

    query_table = '''
        SELECT * FROM Students;'''

    # cursor.execute(query_table)

    # fetching methods and storing into all_students
    all_students = cursor.fetchall()

    for student in all_students:        # printing the fetched data
        print(student)

    # # QUERYING for one student or ID
    # query_id = '''
    #     SELECT * FROM Students
    #         WHERE id = 11;'''
    # cursor.execute(query_id)
    # id = cursor.fetchall()
    # print(id)
    
    # UPDATING EXISTING RECORDS
    update_query = '''
        UPDATE Students
            SET age = ?
                WHERE name = ?;
    '''
    # Data for the update
    new_age = 30
    name = 'Ranbir Mand'

    # Execute the SQL command with the data
    cursor.execute(update_query, (new_age, name))

    connection.commit()

    print(f"Updated {name} to {new_age}")
    # No need to call connection.close(); it's done automatically!