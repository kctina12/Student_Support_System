from getpass import getpass

from app import app
from models import db, User
from werkzeug.security import generate_password_hash

with app.app_context():
    full_name = input("Enter staff full name: ").strip()
    email = input("Enter staff email: ").strip().lower()
    password = getpass("Enter staff password: ")

    if not full_name or not email or not password:
        print("All fields are required.")

    elif User.query.filter_by(email=email).first():
        print("A user with this email already exists.")

    elif len(password) < 12:
        print("Password must be at least 12 characters.")

    else:
        staff = User(
            full_name=full_name,
            email=email,
            password_hash=generate_password_hash(password),
            role="support_staff"
        )

        db.session.add(staff)
        db.session.commit()

        print("Staff account created successfully!")