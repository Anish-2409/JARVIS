import sqlite3 as sql
from datetime import datetime as dt 

def init_db():
    with sql.connect("memory.db") as connection:
        cursor = connection.cursor()
        cursor.execute('''create table if not exists messages(
                        id integer primary key autoincrement,
                        role text not null,
                        content text not null, 
                        timestamp text not null ) ''')
        connection.commit()
    connection.close()

def save_message(role , content):
    try:
        with sql.connect("memory.db") as connection:
            cursor = connection.cursor()
            query =''' insert into messages (role, content , timestamp) values(?,?,?)'''
            cursor.execute(query , (role , content , dt.now().isoformat()))
            connection.commit()
        connection.close()
    except Exception as error:
        print(f"Database error:{error}")

def get_recent_messages(limit=10):
    with sql.connect("memory.db") as connection:
        cursor = connection.cursor()
        query='''select * from messages order by id desc limit ?'''
        cursor.execute(query , (limit,))
        records=cursor.fetchall()
        records.reverse()
    connection.close()
    return records

def clear_history():
    with sql.connect("memory.db") as connection:
        cursor = connection.cursor()
        query='''delete from messages'''
        cursor.execute(query)
        connection.commit()
    connection.close()

if __name__ == "__main__":
    init_db()