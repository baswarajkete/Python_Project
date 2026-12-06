from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

@app.get("/employee")
def get_employee():
    return {
        "emp_id": 101,
        "name": "Baswaraj",
        "department": "QA"
    }