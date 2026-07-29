from flask_mail import Message
from app.extensions import mail


def send_otp_email(email, otp):

    msg = Message(
        subject="Insighthub Email Verification",
        recipients=[email]
    )

    msg.body = f"""
Hello,

Thank you for registering on InsightHub.

Your one time password(otp) is:

{otp}

This otp will expire in 10 minutes.


If you did not create an account, please ignore this email.Message

Regards,
InsightHub Team
"""

    mail.send(msg)
