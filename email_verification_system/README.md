# Email Verification System

A Flask-based email verification system using Celery for asynchronous email sending.

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Set up Redis (for Celery broker):
   - Install Redis from https://redis.io/download
   - Start Redis server

3. Configure email settings in `config.py`:
   - Use Mailtrap for testing: https://mailtrap.io/
   - Or configure with your SMTP provider

4. Run the application:
   ```
   python app.py
   ```

5. In a separate terminal, run Celery worker:
   ```
   celery -A celery_app worker --loglevel=info
   ```

## API Endpoints

- POST /register: Register a new user
  - Body: {"email": "user@example.com", "password": "password"}
- GET /activate/<token>: Activate account using the token from email

## Testing

Use tools like Postman or curl to test the registration endpoint.
