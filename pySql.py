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
    
    # COMMIT the CHANGES

    connection.commit()

    # No need to call connection.close(); it's done automatically!