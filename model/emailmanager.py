

import smtplib, ssl
from email.message import EmailMessage
import os
from .jwtmanager import validateToken
from .schemas import Users

msg = EmailMessage()

def sendEmail(toEmail, db): 
    user_emailid = toEmail
    user = db.query(Users.password).filter(Users.emailid == user_emailid).first()

    if not user:
        return {"code": 404, "msg": "Invalid User!"}

    mailContent = f"""
                    <p>Dear User,</p>
                    <p>Your password is <b>{user[0]}</b></p>
                    """
    msg['Subject'] = "STH - Password Recovery"
    msg["To"] = user_emailid
    msg.add_alternative(mailContent, subtype='html')

    try:
        with smtplib.SMTP(os.getenv("SMTP_HOST"), os.getenv("SMTP_PORT")) as server:
            server.starttls(context=ssl.create_default_context())
            server.login(os.getenv("SENDER_EMAIL"), os.getenv("APP_PASSWORD"))
            server.send_message(msg)
        return {"code": 200, "msg": "Email sent successfully!"}
    except Exception as e:
        return {"code": 404, "msg": e}