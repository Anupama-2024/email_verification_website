import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///app.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Email configuration (use Mailtrap or Gmail for testing)
    MAIL_SERVER = 'smtp.mailtrap.io'  # Change to your SMTP server
    MAIL_PORT = 2525  # Change to your port
    MAIL_USE_TLS = True
    MAIL_USE_SSL = False
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME') or 'your-mailtrap-username'
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD') or 'your-mailtrap-password'
    MAIL_DEFAULT_SENDER = 'noreply@example.com'

    # Celery configuration
    CELERY_BROKER_URL = os.environ.get('CELERY_BROKER_URL') or 'redis://localhost:6379/0'
    CELERY_RESULT_BACKEND = os.environ.get('CELERY_RESULT_BACKEND') or 'redis://localhost:6379/0'
