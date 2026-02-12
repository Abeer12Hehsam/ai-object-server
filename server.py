from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

current_object = "calculator"

class ObjectRequest(BaseModel):
    object_name: str

@app.get("/")
def home():
    return {"status": "API is running", "current_object": current_object}

@app.post("/set-object")
def set_object(request: ObjectRequest):
    global current_object
    current_object = request.object_name
    return {"message": f"Now detecting {current_object}"}

@app.get("/get-object")
def get_object():
    return {"current_object": current_object}
