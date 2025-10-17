from flask import Flask
from flask_mail import Mail
from config import Config
from models import db
from routes import bp
from celery_app import celery

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    app.mail = Mail(app)

    app.register_blueprint(bp)

    with app.app_context():
        db.create_all()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
