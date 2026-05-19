#this file will contain the main logic for app and api routes
import fastapi
from typing import Optional
from pydantic import BaseModel, Field
import sqlite3
from database import *
from schemas import *

api = fastapi.FastAPI()

#CREATE Todo 
#when user hits create button, taskName, desc, priority, status are extracted from user response and save under their respective variables with help of
#schema. Once extracted these values are input into the database
@api.post('/todo')
def addtodo(todo: TodoCreate):
    query = ("INSERT INTO todos (taskName, desc, priority, status) VALUES(?,?,?,?)")
    c.execute(query,(todo.taskName, todo.desc, todo.priority, todo.status))
    conn.commit()

#UPDATE Todo
#when user chooses to update a todo, they will select on the todo and click the update option. They can then input the fields they want to update, 
#unchanged fields will be None. The changes are fitted into the schema template and returned together with the todo_id as part of the api. 
#with this info, the database is updated
@api.put('/todo/{todo_id}')
def updatetodo(todo_id:int, todo: TodoUpdate):
    query = ("UPDATE todos SET taskName = COALESCE(?,taskName), desc = COALESCE(?,desc), priority = COALESCE(?,priority), status = COALESCE(?,status), WHERE ID = ?")
    c.execute(query, (todo.taskName, todo.desc, todo.priority, todo.status, todo_id))
    conn.commit
    
