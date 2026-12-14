    import sqlite3 as sql
    from datetime import datetime as dt 

    def init_db():
        connection=None
        try:
            with sql.connect("memory.db") as connection:
                cursor = connection.cursor()
                cursor.execute('''create table if not exists messages(
                                id integer primary key autoincrement,
                                role text not null,
                                content text not null, 
                                timestamp text not null ) ''')
        except sql.Error as error:
            print(f"Database error:{error}")
        finally :
            if connection is not None:
                connection.close()

    def save_message(role , content):
        connection=None
        try:
            with sql.connect("memory.db") as connection:
                cursor = connection.cursor()
                query =''' insert into messages (role, content , timestamp) values(?,?,?)'''
                cursor.execute(query , (role , content , dt.now().isoformat()))
        except sql.Error as error:
            print(f"Database error:{error}")
        finally :
            if connection is not None:
                        connection.close()


    def get_recent_messages(limit=10):
        connection=None
        try:
            with sql.connect("memory.db") as connection:
                cursor = connection.cursor()
                query='''select * from messages order by id desc limit ?'''
                cursor.execute(query , (limit,))
                records=cursor.fetchall()
                records.reverse()
            return records
        except sql.Error as error:
            print(f"Database error:{error}")
            return []
        finally :
            if connection is not None:
                connection.close()

    def clear_history():
        connection=None
        try:
            with sql.connect("memory.db") as connection:
                cursor = connection.cursor()
                query='''delete from messages'''
                cursor.execute(query)
        except sql.Error as error:
            print(f"Database error:{error}")
        finally :
            if connection is not None:
                connection.close()


