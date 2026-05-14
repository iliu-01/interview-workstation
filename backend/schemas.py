"""Pydantic request/response schemas."""
from typing import Optional

from pydantic import BaseModel, Field


class UserRegister(BaseModel):
    username: str = Field(min_length=2, max_length=50)
    password: str = Field(min_length=4, max_length=50)


class UserLogin(BaseModel):
    username: str
    password: str


class UserOut(BaseModel):
    id: int
    username: str
    role: str = "user"

    model_config = {"from_attributes": True}


class AdminUserOut(BaseModel):
    id: int
    username: str
    role: str
    created_at: str

    model_config = {"from_attributes": True}


class TokenOut(BaseModel):
    token: str
    user: UserOut


class ApplicationCreate(BaseModel):
    company: str = Field(min_length=1, max_length=100)
    position: str = Field(min_length=1, max_length=100)
    status: str = Field(default="wishlist")
    salary: str = ""
    notes: str = ""
    url: str = ""


class ApplicationUpdate(BaseModel):
    company: Optional[str] = None
    position: Optional[str] = None
    status: Optional[str] = None
    salary: Optional[str] = None
    notes: Optional[str] = None
    url: Optional[str] = None


class ApplicationOut(BaseModel):
    id: int
    user_id: int
    company: str
    position: str
    status: str
    salary: str
    notes: str
    url: str
    created_at: str

    model_config = {"from_attributes": True}
