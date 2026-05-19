#this file will contain the main logic for app and api routes
import fastapi
from typing import Optional
from pydantic import BaseModel, Field
import sqlite3