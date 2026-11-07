from datetime import datetime, timezone

from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import CheckConstraint

db = SQLAlchemy()


# 1. USERS TABLE
class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    submitted_cases = db.relationship(
        "SupportCase",
        foreign_keys="SupportCase.student_id",
        back_populates="student"
    )

    assigned_cases = db.relationship(
        "SupportCase",
        foreign_keys="SupportCase.assigned_staff_id",
        back_populates="assigned_staff"
    )


# 2. CATEGORIES TABLE
class Category(db.Model):
    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True)
    category_name = db.Column(
        db.String(80), unique=True, nullable=False
    )
    description = db.Column(db.Text)


# 3. SUPPORT CASES TABLE
class SupportCase(db.Model):
    __tablename__ = "support_cases"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    assigned_staff_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True
    )

    category_id = db.Column(
        db.Integer,
        db.ForeignKey("categories.id"),
        nullable=False
    )

    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(30), default="Submitted")
    priority = db.Column(db.String(20), default="Normal")

    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    student = db.relationship(
        "User",
        foreign_keys=[student_id],
        back_populates="submitted_cases"
    )

    assigned_staff = db.relationship(
        "User",
        foreign_keys=[assigned_staff_id],
        back_populates="assigned_cases"
    )

    category = db.relationship("Category")

    updates = db.relationship(
        "CaseUpdate",
        back_populates="support_case",
        cascade="all, delete-orphan"
    )


# 4. CASE UPDATES TABLE
class CaseUpdate(db.Model):
    __tablename__ = "case_updates"

    id = db.Column(db.Integer, primary_key=True)

    case_id = db.Column(
        db.Integer,
        db.ForeignKey("support_cases.id"),
        nullable=False
    )

    staff_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    update_message = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(30), nullable=False)

    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    support_case = db.relationship(
        "SupportCase",
        back_populates="updates"
    )


# 5. AUDIT LOGS TABLE
class AuditLog(db.Model):
    __tablename__ = "audit_logs"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True
    )

    action = db.Column(db.String(100), nullable=False)
    entity_type = db.Column(db.String(50))
    entity_id = db.Column(db.Integer)

    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
