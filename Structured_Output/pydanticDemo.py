from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class Student(BaseModel):
    name: str = "Unknown"  # unknown is default value
    age: Optional[int] = None  # age is optional and defaults to None
    # email: EmailStr
    cgpa: float = Field(
        gt=0.0, lt=10.0, description="CGPA must be between 0.0 and 10.0"
    )


newStudent = {
    "name": "John Doe",
    "age": 20,
    # "email": "john.doe@example.com",
    "cgpa": 18.5,
}
student = Student(**newStudent)
print(student)
