from fastapi import APIRouter, Depends, Header, Request
from sqlalchemy.orm import Session
from database.mysqldb import getConnection
from model.schemas import *
from model import usermanager as UM
from model import emailmanager as EM

router = APIRouter(prefix="/users")

@router.post("/signup")
def registration(U: UsersSchema, db: Session = Depends(getConnection)):
    return UM.registration(U, db)

@router.post("/signin")
def signin(U: UsersSchema, db: Session = Depends(getConnection)):
    return UM.signin(U, db)

@router.get("/uname")
def uname(token:str = Header(...), db:Session = Depends(getConnection)):
    return UM.uname(token, db)

@router.get("/forgotpassword/{toemail}")
def forgotpassword(toemail: str,db: Session = Depends(getConnection)):
    return EM.sendEmail(toemail, db)

@router.get("/getuser")
def getuser(token: str = Header (...),db: Session=Depends(getConnection)):
    return UM.getuser(token, db)

@router.get("/getallusers/{page}/{size}")
def getallusers(page: int, size: int,token: str = Header(...),db : Session = Depends(getConnection)):
    return UM.getallusers(page, size, token, db)
