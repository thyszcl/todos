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
    return ('todo added')

#GET Todo
#retrieves all todos from the database, will be presented on app/web page. Any time any change is made to database 
#this will be called to update data on app/web page. 
@api.get('/todo')
def gettodos(todo: Todo):
    c.execute("SELECT * FROM todos")
    entries = c.fetchall()
    for entry in entries:
        print(entry)

#UPDATE Todo
#when user chooses to update a todo, they will select on the todo and click the update option. They can then input the fields they want to update, 
#unchanged fields will be None. The changes are fitted into the schema template and returned together with the todo_id as part of the api. 
#with this info, the database is updated
@api.put('/todo/{todo_id}')
def updatetodo(todo_id:int, todo: TodoUpdate):
    query = ("UPDATE todos SET taskName = COALESCE(?,taskName), desc = COALESCE(?,desc), priority = COALESCE(?,priority), status = COALESCE(?,status) WHERE ID = ?")
    c.execute(query, (todo.taskName, todo.desc, todo.priority, todo.status, todo_id))
    conn.commit()
    return ('todo updated')

#Mark todo as done
#When user wants to mark todo as done, they will click on todo and select mark as done option. This will trigger the api that sends the todo_id to the
#backend. With the id, the corresponding todo will be updated to change status to 1 = Completed
@api.put('/tododone/{todo_id}')
def markasdone(todo_id:int):
    c.execute("UPDATE todos SET status = '1' WHERE ID = ?", (todo_id))
    conn.commit()
    return ('marked as done')


#DELETE Todo
#when user chooses to delete a todo, they will click on todo and click the delete option. This will trigger the delete api call that sends the todo_id 
#to the backend. With this id, the corresponding entry will be deleted from the database
@api.delete('/todo/{todo_id}')
def deletetodo(todo_id:int):
    c.execute("DELETE from todos WHERE ID = ?", (todo_id))
    conn.commit()
    return ('todo deleted')



