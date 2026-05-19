#this file will contain all database interaction code. Any code regarding info withdrawal or info updating/adding will be here

import sqlite3
from schemas import *
#conn is the connection established between code and the database. If todo.db is not already in files, todo.db will be created and connected to
conn = sqlite3.connect('todo.db') 
#c is the cursor. All changes to database must first be executed through the cursor. 
c = conn.cursor()
c.execute(""" CREATE TABLE IF NOT EXISTS todos(
          ID INTEGER PRIMARY KEY AUTOINCREMENT,
          taskName TEXT NOT NULL,
          desc TEXT,
          priority TEXT, 
          status BOOLEAN DEFAULT 0     
)""")
# Column Defining Syntax: column_name   DATA_TYPE   CONSTRAINTS   DEFAULT default_value
# todo column: ID TaskName Desc Priority Status

def addtodo():
    pass

def deletetodo():
    pass

def updatetodo():
    pass
