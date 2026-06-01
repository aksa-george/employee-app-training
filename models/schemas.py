
from pydantic import BaseModel, Field, ConfigDict, field_validator, model_validator, EmailStr
from datetime import datetime 
from fastapi import HTTPException, status
from auth import utilis

class Create_Address_Input(BaseModel):
    line_1: str
    city: str
    postal_code: str
    country: str

    @field_validator("postal_code")
    @classmethod
    def validate_postal_code(cls, v: str) -> str:
        if not v.isdigit():
            raise ValueError("Postal code must contain only digits (0-9)")
        return v
    
    @model_validator(mode="after")

    def postal_code_length_for_country(self):

        country = self.country.strip().upper()

        n = len(self.postal_code)

        if country in ("US", "USA") and n != 5:

            raise ValueError("US ZIP codes must be exactly 5 digits")

        elif country == "IN" and n != 6:

            raise ValueError("Indian PIN codes must be exactly 6 digits")

        return self




class Create_Address_Response_Employee(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    line_1 : str 
    city: str
    postal_code: str
    country : str




class Create_Department_Response(BaseModel):
    model_config = ConfigDict (from_attributes= True)
    id : int
    name : str




class Create_Departments_of_Employee_Response(BaseModel):
    model_config = ConfigDict (from_attributes= True)
    id : int
    name : str
    departments: list[Create_Department_Response] | None=None


class Assign_Employee_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    employee_id :int
    department_id: int



class Create_Employee_Input(BaseModel):
    model_config = ConfigDict( str_strip_whitespace= True, extra= 'forbid')
    name:str = Field(min_length = 3)
    email: EmailStr
    age: int =  Field (ge=18, le=70)
    address: Create_Address_Input | None = None
    password: str = Field( min_length= 6)
    department_id:list[int] 
    role : str




class Create_Employee_Response (BaseModel):
    model_config = ConfigDict(from_attributes= True)
    id : int
    name: str
    email : str
    age: int | None = None
    role: str
    addresses: list[Create_Address_Response_Employee] |None = None
    department: list[Create_Department_Response] |None = None


class Get_Employee_Address_Response(BaseModel):
    model_config = ConfigDict(from_attributes= True)
    id : int
    name: str
    addresses: list[Create_Address_Response_Employee] |None = None



class Get_Employee_id (BaseModel):
    model_config = ConfigDict(from_attributes= True)
    id : int
    name: str
    email : str
    created_at: datetime
    updated_at: datetime
    age: int | None = None
    addresses: list[Create_Address_Response_Employee] |None = None
    departments: list[Create_Department_Response]| None=None



class Get_Employee_Name (BaseModel):
    model_config = ConfigDict(from_attributes= True)
    id : int
    name: str
    email : str
    age: int | None = None
    addresses: list[Create_Address_Response_Employee] |None = None
    departments: list[Create_Department_Response]| None=None


class Update_Employee_input(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra= "forbid")
    name:str = Field(min_length = 3)
    email: EmailStr
    age: int =  Field (ge=18, le=70)



class Update_password (BaseModel):
    model_config = ConfigDict( str_strip_whitespace= True, extra= 'forbid')
    new_password: str = Field( min_length= 6)




    