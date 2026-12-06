from datetime import datetime, timezone

from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import CheckConstraint

db = SQLAlchemy()


def current_utc_time():
    """Return the current UTC date and time."""
    return datetime.now(timezone.utc)


# 1. USERS TABLE
class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    # Student, support_staff or admin
    role = db.Column(db.String(20), nullable=False)

    # Student information
    course = db.Column(db.String(150), nullable=True)

    created_at = db.Column(
        db.DateTime(timezone=True),
        default=current_utc_time,
        nullable=False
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

    case_updates = db.relationship(
        "CaseUpdate",
        foreign_keys="CaseUpdate.staff_id",
        back_populates="staff"
    )

    audit_logs = db.relationship(
        "AuditLog",
        back_populates="user"
    )


# 2. CATEGORIES TABLE
class Category(db.Model):
    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True)

    category_name = db.Column(
        db.String(80),
        unique=True,
        nullable=False
    )

    description = db.Column(db.Text)

    support_cases = db.relationship(
        "SupportCase",
        back_populates="category"
    )


# 3. SUPPORT CASES TABLE
class SupportCase(db.Model):
    __tablename__ = "support_cases"

    __table_args__ = (
        CheckConstraint(
            "status IN ('New', 'In Progress', "
            "'Awaiting Student', 'Closed')",
            name="check_case_status"
        ),
    )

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

    status = db.Column(
        db.String(30),
        default="New",
        nullable=False
    )

    priority = db.Column(
        db.String(20),
        default="Normal",
        nullable=False
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        default=current_utc_time,
        nullable=False
    )

    last_updated_at = db.Column(
        db.DateTime(timezone=True),
        default=current_utc_time,
        onupdate=current_utc_time,
        nullable=False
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

    category = db.relationship(
        "Category",
        back_populates="support_cases"
    )

    updates = db.relationship(
        "CaseUpdate",
        back_populates="support_case",
        cascade="all, delete-orphan"
    )

    internal_notes = db.relationship(
        "InternalNote",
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
        default=current_utc_time,
        nullable=False
    )

    support_case = db.relationship(
        "SupportCase",
        back_populates="updates"
    )

    staff = db.relationship(
        "User",
        foreign_keys=[staff_id],
        back_populates="case_updates"
    )


# 5. INTERNAL STAFF NOTES TABLE
class InternalNote(db.Model):
    __tablename__ = "internal_notes"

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

    note = db.Column(db.Text, nullable=False)

    created_at = db.Column(
        db.DateTime(timezone=True),
        default=current_utc_time,
        nullable=False
    )

    support_case = db.relationship(
        "SupportCase",
        back_populates="internal_notes"
    )

    staff = db.relationship("User")


# 6. AUDIT LOGS TABLE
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
        default=current_utc_time,
        nullable=False
    )

    user = db.relationship(
        "User",
        back_populates="audit_logs"
    )
