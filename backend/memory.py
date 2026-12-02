import sqlite3 as sql
from datetime import datetime as dt 

def init_db():
    connection = sql.connect("memory.db")
    cursor=connection.cursor()
    cursor.execute('''create table if not exists messages(
                    id integer primary key autoincrement,
                    role text not null,
                    content text not null, 
                    timestamp text not null ) ''')
    connection.commit()
    connection.close()

def save_message(role , content):
    connection = sql.connect("memory.db")
    cursor =connection.cursor()
    query=''' insert into messages (role, content , timestamp) values(?,?,?)'''
    cursor.execute(query , (role , content , dt.now().isoformat()))
    connection.commit()
    connection.close()

def get_recent_messages(limit=10):
    connection = sql.connect("memory.db")
    cursor =connection.cursor()
    query='''select * from messages order by id desc limit ?'''
    cursor.execute(query , (limit,))
    records=cursor.fetchall()
    records.reverse()
    connection.close()
    return records

def clear_history():
    connection = sql.connect("memory.db")
    cursor = connection.cursor()
    query='''delete from messages'''
    cursor.execute(query)
    connection.commit()
    connection.close()


if __name__ == "__main__":
    init_db()

