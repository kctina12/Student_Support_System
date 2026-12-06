Student Support Case Management System

A web-based application developed with Python and Flask to help universities manage student support requests through a centralised platform.

Project status: In development  
Language: Python 3.12+  
Framework: Flask  
Database: SQLite

Academic project notice: This application was developed for an MSc Data Science and Artificial Intelligence assessment. It is intended for demonstration and educational purposes and should not be used to store real student data.

 Table of Contents

1. Project Overview
2. Problem Statement
3. Objectives
4. Technologies Used
5. Features Implemented
6. Project Structure
7. Installation and Setup
8. Security Considerations
9. Testing
10. Limitations and Future Improvements
11. Screenshots
12. Author

 1. Project Overview

The Student Support Case Management System provides a centralised platform where students can register, log in and submit support requests relating to:

- Academic difficulties
- Financial concerns
- Wellbeing
- Disability support
- Accommodation issues
- Other support needs

Authorised support staff can access submitted cases, assign cases to staff members, update case statuses, record progress and maintain confidential internal notes.

The system distinguishes between student and staff access to protect sensitive support information.

 2. Problem Statement

Universities may rely on emails and spreadsheets to manage student support requests. These manual processes can result in delayed responses, inconsistent record keeping, limited accountability and risks of confidential information being exposed.

This project addresses these challenges by providing a centralised web application for submitting, tracking and managing student support cases.

3. Objectives

- Provide student registration and secure login.
- Allow students to submit support requests.
- Organise requests into relevant support categories.
- Allow students to view their own submitted cases.
- Enable authorised staff to manage and assign cases.
- Support case status updates and progress tracking.
- Maintain confidential staff-only notes.
- Support accountability through case records and an audit-log data model.
- Apply security controls to protect student information.

 4. Technologies Used

 Area | Technology
 Programming language | Python 3.12 
 Web framework | Flask 
 Database | SQLite 
 ORM | Flask-SQLAlchemy / SQLAlchemy 
 Authentication | Flask-Login 
 Forms and CSRF protection | Flask-WTF / WTForms 
 Password security | Werkzeug 
 Environment configuration | python-dotenv 
 Frontend | HTML and CSS 
 Testing | pytest 
 Version control | Git and GitHub 
 Development environment | Visual Studio Code 

 5. Features Implemented

- Student registration and login.
- Secure password hashing.
- Student support request submission.
- Support categories.
- Student dashboard showing their own cases.
- Student case details and progress updates.
- Staff dashboard and case management.
- Case assignment to support staff.
- Case status management.
- Staff-only internal notes.
- Case update records.
- Role-based access control.
- Audit log model prepared for recording staff activities.
- Form validation and CSRF protection.

 6. Project Structure

Student_Support_System
│
├── test
│   └── test_student_access.py
│
├── templates
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── home.html
│   ├── submit_case.html
│   ├── staff_dashboard.html
│   ├── staff_cases.html
│   ├── staff_case_detail.html
│   └── student_case_detail.html
│
├── app.py
├── config.py
├── models.py
├── forms.py
├── create_staff.py
├── fix_database.py
├── requirements.txt
├── .gitignore
└── README.md

7. Installation and Setup

 Prerequisites
- Python 3.12 or later
- Git
- Visual Studio Code (recommended)

Step 1: Clone the repository
powershell
git clone https://github.com/kctina12/Student_Support_System.git
cd Student_Support_System

Step 2: Create and activate a virtual environment
powershell
py -m venv .venv

Activate the environment:
powershell
.venv/Scripts/Activate.ps1

If PowerShell blocks activation, run:
- powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned

Then activate the environment again.

Step 3: Install dependencies
powershell
py -m pip install -r requirements.txt

Step 4: Configure the secret key

Generate a random secret key:
powershell
py -c "import secrets; print(secrets.token_hex(32))"

Create a '.env' file in the project root and add:

SECRET_KEY=paste-your-generated-secret-key-here

Replace the placeholder with your generated secret key.

Step 5: Run the application
powershell
2. Create and activate a virtual environment
bash
py -m venv .venv
.venv\Scripts\activate.ps1
3. Install dependencies
bash
py -m pip install -r requirements.txt
4. Set a secret key (recommended) by creating '.env' file because your application
loads the key from that file
bash
set SECRET_KEY=your-own-long-random-string
5. Run the application
bash
py app.py
Open your browser and visit:
http://127.0.0.1:5000

Step 6: Run automated tests
powershell
py -m pytest test/test_student_access.py -v

8. Security Considerations
The application incorporates several security controls:

- Password hashing: User passwords are stored as password hashes rather than plain text.
- Authentication: Flask-Login manages authenticated user sessions.
- Role-based access control: Student and staff accounts have different permissions.
- Authorisation checks: Students can only access their own support cases.
- Confidentiality: Internal staff notes are restricted to authorised staff.
- CSRF protection: Flask-WTF protects form submissions against cross-site request forgery.
- Input validation: WTForms validates submitted information.
- Secret management: The application loads its secret key from a local environment configuration file.
- Audit-log model: An audit log database model has been created to support future recording of system activities. Full audit logging functionality remains a future improvement.
The application is an academic prototype. Additional security measures, including production deployment configuration, encrypted database storage, secure cookie settings, backups and more extensive security testing, would be required before real-world use.

9. Testing

Automated tests were implemented using pytest.
SCREENSHOTS
NOTE: Screenshots will be added as the interface is completed.
Screenshots

# Student Dashboard
![Student Dashboard](screenshots/student_dashboard.png)

# Staff Case Management
![Staff Case Management](screenshots/staff_case_detail.png)

# Student Access Control
![Access Denied](screenshots/access_control.png)

# Support Request Form
![Support Request Form](screenshots/submit_case.png)

The current test suite contains seven tests covering:

1. Preventing students from viewing another student's case.
2. Preventing students from accessing the staff dashboard.
3. Preventing students from adding internal staff notes.
4. Confirming that support staff can access the staff dashboard.
5. Confirming that support staff can add internal notes.
6. Ensuring students cannot see internal staff notes.
7. Rejecting support request titles that are too short.

Latest test result:** 7 passed.

These tests verify selected application functionality and access-control behaviours. They do not represent a complete security assessment.

10. Limitations and Future Improvements

Potential improvements include:
- Email notifications for case updates.
- File attachments for supporting evidence.
- More comprehensive unit, integration and security testing.
- Database encryption and secure backup mechanisms.
- Improved administrative user-management functionality.
- Production deployment using a secure web server.
- Enhanced monitoring and reporting features.
- Formal database migrations.
- Further development and integration of audit logging.
  
11. Screenshots

Screenshots of the student interface, staff dashboard, case-management pages and access-control features will be included to demonstrate the application.
- student_login.png
- student_dashboard.png
- submit_case.png
- staff_dashboard.png
- staff_cases.png
- access_control.png

12. Author
Faustina Kelechi Ewulonu 
MSc Data Science and Artificial Intelligence  
GitHub: [@kctina12](https://github.com/kctina12)



