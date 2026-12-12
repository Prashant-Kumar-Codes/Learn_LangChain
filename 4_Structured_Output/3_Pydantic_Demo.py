from pydantic import BaseModel, EmailStr, Field
from typing import Optional 

class Student(BaseModel):
    name: Optional[str] = None
    roll_no: int
    email: Optional[EmailStr] = Field(default = None, discription='college email of student with @college.in ending')
    cgpa: Optional[float] = Field(default=None,  gt=0, lt=10)

new_student = {'name':'Prashant', 'roll_no':250100}

student = Student(**new_student)
student2 = Student(**{'roll_no': 3532})
student3 = Student(**{'name':'Alpha', 'roll_no':'22324', 'email':'alpha@college.in'})
student3 = Student(**{'name':'Beta', 'roll_no':'22324', 'email':'beta@college.in', 'cgpa':7.5})

print(student)
print(student2)
print(student3)
print(student.dict()['name'])