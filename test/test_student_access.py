import pytest

from app import create_app
from models import db, User, Category, SupportCase, InternalNote
from werkzeug.security import generate_password_hash


@pytest.fixture
def app():
    test_app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite://",
        "WTF_CSRF_ENABLED": False,
        "SECRET_KEY": "test-secret-key"
    })

    with test_app.app_context():
        db.create_all()

        category = Category.query.filter_by(
            category_name="Financial"
        ).first()

        student_one = User(
            full_name="Student One",
            email="student1@test.com",
            password_hash=generate_password_hash("TestPassword123!"),
            role="student"
        )

        student_two = User(
            full_name="Student Two",
            email="student2@test.com",
            password_hash=generate_password_hash("TestPassword123!"),
            role="student"
        )

        staff_user = User(
            full_name="Support Staff",
            email="staff@test.com",
            password_hash=generate_password_hash("StaffPassword123!"),
            role="support_staff"
        )

        db.session.add_all([student_one, student_two, staff_user])
        db.session.commit()

        case = SupportCase(
            student_id=student_one.id,
            category_id=category.id,
            title="Finance enquiry",
            description="I need help with tuition fees",
            status="New",
            priority="Normal"
        )

        db.session.add(case)
        db.session.commit()

    yield test_app

    with test_app.app_context():
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()


def test_student_cannot_view_another_students_case(client, app):
    with app.app_context():
        case = SupportCase.query.filter_by(
            title="Finance enquiry"
        ).first()

        case_id = case.id

    client.post(
        "/login",
        data={
            "email": "student2@test.com",
            "password": "TestPassword123!"
        },
        follow_redirects=True
    )

    response = client.get(f"/my-cases/{case_id}")

    assert response.status_code == 404


def test_student_cannot_access_staff_dashboard(client):
    client.post(
        "/login",
        data={
            "email": "student2@test.com",
            "password": "TestPassword123!"
        },
        follow_redirects=True
    )

    response = client.get("/staff/cases")

    assert response.status_code == 403

# THIRD TEST
def test_student_cannot_add_internal_staff_note(client):
    client.post(
        "/login",
        data={
            "email": "student2@test.com",
            "password": "TestPassword123!"
        },
        follow_redirects=True
    )

    response = client.post(
        "/staff/cases/1/notes",
        data={
            "note": "Unauthorised student note"
        }
    )
    assert response.status_code == 403

# FOURTH TEST
def test_support_staff_can_access_staff_dashboard(client):
    client.post(
        "/login",
        data={
            "email": "staff@test.com",
            "password": "StaffPassword123!"
        },
        follow_redirects=True
    )

    response = client.get("/staff/dashboard")

    assert response.status_code == 200

def test_support_staff_can_access_staff_dashboard(client):
    client.post(
        "/login",
        data={
            "email": "staff@test.com",
            "password": "StaffPassword123!"
        },
        follow_redirects=True
    )

    response = client.get("/staff/dashboard")

    assert response.status_code == 200


def test_support_staff_can_add_internal_note(client, app):
    client.post(
        "/login",
        data={
            "email": "staff@test.com",
            "password": "StaffPassword123!"
        },
        follow_redirects=True
    )

    response = client.post(
        "/staff/cases/1/notes",
        data={
            "note": "Staff has reviewed this student enquiry."
        }
    )

    assert response.status_code == 302

    with app.app_context():
        note = InternalNote.query.filter_by(
            note="Staff has reviewed this student enquiry."
        ).first()

        assert note is not None

def test_student_cannot_see_internal_staff_notes(client, app):
    with app.app_context():
        case = SupportCase.query.filter_by(
            title="Finance enquiry"
        ).first()

        staff_user = User.query.filter_by(
            email="staff@test.com"
        ).first()

        confidential_note = "CONFIDENTIAL STAFF NOTE - Internal review only."

        note = InternalNote(
            case_id=case.id,
            staff_id=staff_user.id,
            note=confidential_note
        )

        db.session.add(note)
        db.session.commit()

        case_id = case.id

    client.post(
        "/login",
        data={
            "email": "student1@test.com",
            "password": "TestPassword123!"
        },
        follow_redirects=True
    )

    response = client.get(f"/my-cases/{case_id}")

    assert response.status_code == 200
    assert confidential_note.encode() not in response.data


def test_support_request_rejects_short_title(client, app):
    client.post(
        "/login",
        data={
            "email": "student1@test.com",
            "password": "TestPassword123!"
        },
        follow_redirects=True
    )

    response = client.post(
        "/submit-case",
        data={
            "title": "Help",
            "category": "Financial",
            "description": "I need assistance with my university tuition fees."
        },
        follow_redirects=True
    )

    assert response.status_code == 200

    with app.app_context():
        short_case = SupportCase.query.filter_by(title="Help").first()
        assert short_case is None
