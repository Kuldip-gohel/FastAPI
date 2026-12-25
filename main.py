from fastapi import FastAPI

app = FastAPI()

# define endpoint

@app.get("/") # create route
def hello():
    return {"message": "Hello, World!"}

@app.get("/about")
def about():
    return {"message": "This is a FastAPI application."}