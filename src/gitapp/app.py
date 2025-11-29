from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to my FastAPI app!"}
    
@app.get("/home")
def jan():
    return {"message": "Welcome to home page"}
