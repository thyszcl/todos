#this file will contain all the pydantic models/schemas to filter/control input from frontend and output to frontend
from pydantic import BaseModel, Field 

class TodoBase(BaseModel):  #base template - contains only user assigned fields
    taskName: str = Field(description='task name assigned by user') 
    desc: str = Field(description='task name assigned by user')  
    priority: str = Field(description = 'task priority - high med low - set by user') 
    status: str = Field(description = 'task status set by user, boolean value - 0=True 1=False') 

class Todo(TodoBase): # template used for storage in database and presentation to user - ID is field assigned by database not user
    ID: int = Field(description='database given todo ID') 

class TodoCreate(TodoBase): # template used when user attempts to create todos. Only user assigned values are necessary
    pass 

class TodoUpdate(BaseModel):
    #the fields will either take in a string value or a None value
    taskName: str|None = Field(description='task name assigned by user') 
    desc: str|None = Field(description='task name assigned by user')  
    priority: str|None = Field(description = 'task priority - high med low - set by user') 
    status: str|None = Field(description = 'task status set by user, boolean value - 0=True 1=False') 

