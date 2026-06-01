
from pydantic import BaseModel, ConfigDict, Field

class Employee_response(BaseModel):
    model_config = ConfigDict( from_attributes= True)
    id:int
    name:str
class Create_Department_Employee_Response(BaseModel):
    model_config = ConfigDict (from_attributes= True)
    id : int
    name : str
    employees : list[Employee_response]

class Create_Department_Input(BaseModel):
    model_config = ConfigDict (str_strip_whitespace= True, extra= "forbid")
    name : str = Field (min_length = 3)



class Create_Department_Response(BaseModel):
    model_config = ConfigDict (from_attributes= True)
    id : int
    name : str