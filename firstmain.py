from fastapi import FastAPI

#object initilisation and decide the name for our apllication --> app
app = FastAPI()

#create endpoint
# what action you want to take data RETRIEVE-->get  ADD DATA-->post  UPDATE DATA-->put
# DELETE -->delete

@app.get('/') #basic enpoint /-->home
def index():
    return {'message':'hello Fastapi'}    # fast api --> dictionary
print("helloo")