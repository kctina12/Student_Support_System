from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    BooleanField,
    SubmitField,
    SelectField,
    TextAreaField
)

from wtforms.validators import (
    DataRequired,
    Email,
    Length,
    EqualTo
)


# Student Registration Form
class RegistrationForm(FlaskForm):

    full_name = StringField(
        "Full Name",
        validators=[
            DataRequired(),
            Length(min=2, max=120)
        ]
    )

    email = StringField(
        "Email Address",
        validators=[
            DataRequired(),
            Email(),
            Length(max=150)
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(min=12, message="Password must contain at least 12 characters.")
        ]
    )

    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo("password", message="Passwords must match.")
        ]
    )

    submit = SubmitField("Create Account")


# Student Login Form
class LoginForm(FlaskForm):

    email = StringField(
        "Email Address",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired()
        ]
    )

    remember_me = BooleanField("Remember Me")

    submit = SubmitField("Login")
# Secure Logout Form
class LogoutForm(FlaskForm):
    submit = SubmitField("Logout")

class StaffCaseForm(FlaskForm):
    assigned_staff_id = SelectField("Assigned staff", coerce=int)
    status = SelectField(
        "Status",
        choices=[
            ("New", "New"),
            ("In Progress", "In Progress"),
            ("Awaiting Student", "Awaiting Student"),
            ("Closed", "Closed"),
        ],
        validators=[DataRequired()],
    )
    submit = SubmitField("Save changes")


class InternalNoteForm(FlaskForm):
    note = TextAreaField(
        "Internal note",
        validators=[DataRequired(), Length(min=2, max=5000)],
    )
    submit = SubmitField("Add internal note")


class CaseUpdateForm(FlaskForm):
    update_message = TextAreaField(
        "Case update",
        validators=[DataRequired(), Length(min=2, max=5000)],
    )
    submit = SubmitField("Record update")


# Student Support Request Form
from wtforms import SelectField, TextAreaField
from wtforms.validators import Length

class SupportRequestForm(FlaskForm):

    title = StringField(
        "Request Title",
        validators=[
            DataRequired(),
            Length(min=5, max=150)
        ]
    )

    category = SelectField(
        "Support Category",
        choices=[
            ("", "Select a category"),
            ("Academic", "Academic"),
            ("Financial", "Financial"),
            ("Wellbeing", "Wellbeing"),
            ("Disability", "Disability"),
            ("Accommodation", "Accommodation"),
            ("Other", "Other")
        ],
        validators=[DataRequired()]
    )

    description = TextAreaField(
    "Describe Your Support Request",
    validators=[
        DataRequired(),
        Length(
            min=20,
            max=5000,
            message="Your description must be between 20 and 5000 characters."
        )
    ]
)
    submit = SubmitField("Submit Support Request")
