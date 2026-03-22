from model.schemas import *
from datetime import datetime
from.jwtmanager import *

def registration(U, db):
    user = Users(
        firstname = U.firstname.upper(),
        lastname = U.lastname.upper(),
        phone = U.phone,
        emailid = U.emailid,
        password = U.password,
        timestamp = datetime.now()
    )

    email = db.query(Users).filter(Users.emailid == U.emailid).first()
    if email:
        return {"code": 401, "msg": "Email ID already exist"}

    db.add(user)
    db.commit()
    return {"code":200, "msg" : "Registered Successfully"}

def signin(U, db):
    user = db.query(Users).filter(
        Users.emailid == U.emailid, 
        Users.password == U.password
        ).first()
    
    if not user:
        return {"code": 404, "msg": "Invalid credentials!"}
    
    token = generateToken(user.emailid, user.role)
    
    return {"code":200, "token": token}

def uname(token,db):
    decoded = validateToken(token)
    if not decoded:
        return{"code":401, "msg":"Invalid Token"}
    emailid = decoded["sid"]
    user = db.query(Users.firstname, Users.lastname, Users.role).filter(Users.emailid == emailid).first()
    menulist = db.query(Menus).join(RoleMenus, RoleMenus.menu_id == Menus.id).filter(RoleMenus.role_id == user.role).all()
    return {"code":200,
             "uname" : user.firstname + " " + user.lastname,
             "menulist":menulist}

def getuser(token, db):
    decoded = validateToken(token)
    if not decoded:
        return {"code":401, "msg":"Invalid token!"}
    
    emailid = decoded["sid"]

    users = db.query(
        Users.firstname,
        Users.lastname,
        Users.phone,
        Users.emailid,
        Roles.rolename
    ).join(
            Roles,
            Roles.role == Users.role
    ).filter(
        Users.emailid == emailid
    ).first()

    return{"code":200, "user": {"firstname": users.firstname, "lastname": users.lastname, "phone":users.phone, "emailid": users.emailid, "rolename": users.rolename }}

def getallusers(page, size, token, db):
    decoded = validateToken(token)
    if not decoded:
        return {"code": 401, "msg": "Invalid Token!"}
    
    total = db.query(Users).filter(Users.softdelete == 0).count()
    skip = (page - 1) * size
    totalpage = (total + size -1) // size

    users = db.query(
                        Users.id, 
                        Users.firstname, 
                        Users.lastname, 
                        Users.phone, 
                        Users.emailid, 
                        Users.role, 
                        Roles.rolename
                    ).join(
                         Roles, Roles.role == Users.role
                    ).offset(skip).limit(size).all()
    
    return {"code": 200,
            "page": page,
            "totalpage": totalpage,
            "size": size,
            "pages": [i for i in range(1, totalpage + 1)],
            "users": [{"id": u.id, 
                       "firstname": u.firstname,
                       "lastname": u.lastname,
                       "phone": u.phone,
                       "emailid": u.emailid,
                       "role": u.role,
                       "rolename": u.rolename
                       }for u in users]
            }