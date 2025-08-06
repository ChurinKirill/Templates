from .decorators import DBContext, Logger
from typing import Union

@Logger(DBContext.QueryTypes.SELECT)
@DBContext()
def get_all_users(cursor=None) -> Union[list, None]:
    query = f"""SELECT * FROM users"""
    cursor.execute(query)
    return cursor.fetchall()

@Logger(DBContext.QueryTypes.INSERT)
@DBContext()
def add_user(name: str, pwd: str, cursor=None) -> Union[int, None]:
    query = f"""INSERT INTO users (name, pwd) VALUES ('{name}', '{pwd}') RETURNING id"""
    cursor.execute(query)
    return cursor.fetchone()