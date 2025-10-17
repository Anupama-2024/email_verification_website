# Email Verification System TODO

- [x] Create project directory: email_verification_system
- [x] Set up virtual environment
- [x] Install dependencies: Flask, Flask-SQLAlchemy, Flask-Mail, Celery, redis
- [x] Create Flask app structure (app.py, models.py, routes.py, config.py, celery_app.py)
- [x] Implement User model with email, password, is_active, verification_token
- [x] Create registration endpoint: POST /register (create user, generate token, send email via Celery)
- [x] Implement Celery task for sending verification email
- [x] Create activation endpoint: GET /activate/<token> (verify token, activate user)
- [x] Set up configuration for email (use a test SMTP like Gmail or Mailtrap) and Celery (Redis broker)
- [x] Add run instructions in README.md
- [x] Test the system: register user, check email, activate account (fixed mail initialization)
