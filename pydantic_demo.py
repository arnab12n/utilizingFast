# Data validation 

from fastapi import FastAPI
from pydantic import BaseModel

# Data validation implementation
# Blue print of the class
class User(BaseModel):
    id: int
    name: str


app = FastAPI()


@app.get('/user', response_model=User) # 2 endpoint user 
def get_user(): 
    return User(id=3, name='Iron Man') # PYTANDIC model
