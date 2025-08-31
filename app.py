from pydantic import BaseModel, Field, EmailStr, ValidationError, field_validator


class Address(BaseModel):
    city: str = Field(..., min_length=2)
    street: str = Field(..., min_length=3)
    house_number: int = Field(..., ge=0)


class User(BaseModel):
    name: str = Field(..., pattern="^[A-Za-z ]{2,}$")
    age: int = Field(..., ge=0, le=120)
    email: EmailStr
    is_employed: bool
    address: Address

    @field_validator('age')
    def check_age(cls, v, info):
        is_employed = info.data.get("is_employed")
        if  is_employed and not (18<=v<=65):
           raise ValueError('Age must be between 18 and 65')
        return v


def user_validate(json_data: str):
    try:
        user = User.model_validate_json(json_data)
        print(user)
        return user.model_dump_json()

    except ValidationError as e:
       return str(e)


json_input = """{
    "name": "John Doe",
    "age": 50,
    "email": "john.doe@example.com",
    "is_employed": true,
    "address": {
        "city": "New York",
        "street": "5th Avenue",
        "house_number": 123
    }
}"""

print(user_validate(json_input))







