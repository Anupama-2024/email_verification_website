from celery_app import celery
from flask import current_app
from flask_mail import Message

@celery.task
def send_verification_email(email, token):
    msg = Message(
        'Verify Your Account',
        sender=current_app.config['MAIL_DEFAULT_SENDER'],
        recipients=[email]
    )
    msg.body = f'Click the link to verify your account: http://localhost:5000/activate/{token}'
    msg.html = f'<p>Click the link to verify your account: <a href="http://localhost:5000/activate/{token}">Activate Account</a></p>'

    current_app.mail.send(msg)
