from sqlalchemy import Column, Integer, String, DateTime, func, ForeignKey
from sqlalchemy.orm import relationship
from database.mysqldb import Base
from pydantic import BaseModel
from typing import Optional

class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key = True, index = True, autoincrement = True)
    firstname = Column(String(50), nullable = False)
    lastname = Column(String(50), nullable = False)
    phone   = Column(String(50), nullable = False)
    emailid = Column(String(50), nullable = False, unique = True)
    password = Column(String(50), nullable = False)
    role    =   Column(Integer, nullable = False, server_default="1")
    softdelete = Column(Integer, nullable=False, server_default="0")
    timestamp = Column(DateTime, nullable=False, server_default=func.now())

class UsersSchema(BaseModel):
    firstname: Optional[str] = None
    lastname: Optional[str] = None
    phone: Optional[str] = None
    emailid: Optional[str] = None
    password: Optional[str] = None
    role: Optional[int] = None

class Menus(Base):
    __tablename__ = "menus"
    id = Column(Integer, primary_key = True, index = True, autoincrement = True)
    menu = Column(String(50), nullable = False)
    icon = Column(String(50), nullable = True)

class Roles(Base):
    __tablename__ = "roles"

    role = Column(Integer, primary_key = True)
    rolename = Column(String(50), nullable = False)

    role_menus = relationship("RoleMenus", backref="role")

class RoleMenus(Base):
    __tablename__ = "role_menus"

    role_id = Column(Integer, ForeignKey("roles.role"), primary_key=True)
    menu_id = Column(Integer, ForeignKey("menus.id"), primary_key=True)