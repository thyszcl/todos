#this file will contain the main logic for app and api routes
import fastapi
from typing import Optional
from pydantic import BaseModel, Field
import sqlite3
from database import *
from schemas import *

api = fastapi.FastAPI()

#CREATE Todo
@api.post('/todo')
def addtodo(todo: TodoCreate):
    query = ("INSERT INTO todos (taskName, desc, priority, status) VALUES(?,?,?,?)")
    c.execute(query,(todo.taskName, todo.desc, todo.priority, todo.status))
    conn.commit()


    
