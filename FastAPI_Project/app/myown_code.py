from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
import json
from pathlib import Path as FilePath
from pydantic import BaseModel, Field
from typing import Annotated, Optional


class Employee(BaseModel):
    id: Annotated[str, Field(...,description= 'Emp id of the employee', example='1001')]
    name: Annotated[str, Field(...,description="Name of the employee")]
    emp_id: int
    mobile_no: Annotated[str, Field(...,pattern = r'^[0-9]{10}$')]
    department: Annotated[str, Field(...,description="Name of the departmant")]
    role: Annotated[str, Field(description="Role of the employee")]

class Employee_updates(BaseModel):
    #id: Annotated[Optional[str], Field(default=None)]
    name: Annotated[Optional[str], Field(default=None)]
    emp_id: Annotated[Optional[int], Field(default=None,)]
    mobile_no: Annotated[Optional[str], Field(default=None, pattern = r'^[0-9]{10}$')]
    department: Annotated[Optional[str], Field(default=None)]
    role: Annotated[Optional[str], Field(default=None)]

#------------------------------------file handling------------------------------------------------
# Using pathlib
#data_file = Path(__file__).parent / "data" / "Employee_details.json"
data_file = FilePath(__file__).parent / "data" / "Employee_details2.json"
#data_file = r"C:\Python_Project\FastAPI_Project\app\data\Employee_details.json"

def load_data():
    with open(data_file,'r') as file:
        data = json.load(file)
        return data

def save_data(data):
    with open(data_file, 'w') as f:
        json.dump(data,f)
    
#-------------------------------------Get request------------------------------------------------
app = FastAPI()
@app.get("/")
def greets():
    return {"message": "Welcome to jsk group of companies"}

@app.get("/about")
def about():
    return {"About": "We are here to help you to win your life"}

@app.get('/view')
def view():
    return load_data()

@app.get('/employee/{emp_id}')
def emp_datails(emp_id: str = Path(...,description = 'ID of the employee in DB', example = '1001')):
    data = load_data()
    if emp_id in data:
        return data[emp_id]
    #return {'error':'This emp id is not available' } -- it will show 200 for no data found
    raise HTTPException(status_code=404, detail='Emp id is not available')

@app.get("/sort")
def sort(sortby: str = Query(...,description="Sort on the basis of department, role"), 
         orderby: str = Query('asc', description="sort in asc or desc order")):

    valid_fields = ['department', 'role']

    if sortby not in valid_fields:
        raise HTTPException(status_code=400, detail=f'Invalid select from {valid_fields}')
    if orderby not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail="Invalid order select between asc and desc")

    data = load_data()
    sort_order = True if orderby=='desc' else False
    sorted_data = sorted(data.values(), key = lambda x: x.get(sortby,0),reverse=sort_order)

    return sorted_data

#-----------------------------Post Request------------------------------------------------------
@app.post("/creat")
def create_emp(emp: Employee):
    data = load_data()

    if emp.id in data:
        raise HTTPException(status_code=400, detail="Emp id is already exists")

    data[emp.id]=emp.model_dump(exclude={'id'})

    save_data(data)

    return JSONResponse(status_code=201, content={"message": "Employee added successfully"})

#---------------------------------Put Request------------------------------------------------
@app.put("/edit/{emp_id}")
def empdetailsupdate(emp_update:Employee_updates, emp_id: str = Path(...,description = 'ID of the employee in DB', example = '1001')):
    data = load_data()

    if emp_id not in data:
        raise HTTPException(status_code=400, detail="Employee id is not available")
    employee_details = data[emp_id]
    emp_update_dtls = emp_update.model_dump(exclude_unset=True)

    for key, value in emp_update_dtls.items():
        employee_details[key] = value

    data[emp_id] = employee_details

    save_data(data)
    return JSONResponse(status_code=200, content={"Message": "Employee detals updated"})

#------------------------------Delete Request------------------------------------------------
@app.delete("/delete/{emp_id}")
def Delete_details(emp_id: str):
    data = load_data()

    if emp_id not in data:
        raise HTTPException(status_code=400, detail="Emp id not available")
    
    del data[emp_id]

    save_data(data)
    return JSONResponse(status_code=200, content={"Message": "Employee details deleted"})

