**STUDENT SUPPORT CASE MANAGEMENT SYSTEM

A secure, web-based application that helps universities manage student support requests in one centralised place.

Status - In development
Python -3.12+
Framework - Flask

Note: This is an academic project built for an MSc Data Science and Artificial Intelligence assessment. It is not intended for use with real student data.

Table of Contents
Project Overview
Problem Statement
Objectives
Technologies Used
Features and Progress
Project Structure
Installation and Setup
Security Considerations
Future Improvements
Screenshots
Author
License
Project Overview

The Student Support Case Management System gives students a single platform to register, log in and submit support requests relating to:

Wellbeing
Academic difficulties
Financial concerns
Disability support
Accommodation issues

Authorised university support staff can then manage cases, monitor progress and maintain records of support activity.

Problem Statement

Many universities still rely on emails and manual processes to handle student support requests. This can lead to delayed responses, poor record keeping, difficulty 
tracking cases and the risk of confidential student information being exposed.

This project addresses these issues with a secure, centralised case management application.

Objectives
Provide secure student registration and login.
Allow students to submit support requests.
Organise requests into support categories.
Enable staff to manage and update cases.
Maintain accurate student support records.
Improve communication, accountability and case tracking.
Protect confidential student information.
Technologies Used
Area	               Technology
Language     	       Python
Web framework  	     Flask
Database	           SQLite
ORM                	 Flask-SQLAlchemy
Authentication	     Flask-Login
Frontend	           HTML and CSS
Editor	             Visual Studio Code
Version control	     Git and GitHub

FEATURES AND PROGRESS
✔ Student registration
✔ Secure login and logout
✔ Database-backed user records
 Student support case submission
 Support category management
 Case tracking and status updates
 Role-based access control (student / staff)
 Staff dashboard

Update: the tick good are the ones completed.

PROJECT STRUCTURE

Student_Support_System/
│
├── templates/
│   ├── base.html
│   ├── login.html
│   └── register.html
│
├── app.py
├── config.py
├── models.py
├── requirements.txt
├── .gitignore
└── README.md

The SQLite database (student_support.db) is created automatically when the app first runs and is excluded from version control.

Installation and Setup
Prerequisites
Python 3.12, later
Git
Visual Studio Code 
1. Clone the repository
bash
git clone https://github.com/kctina12/Student_Support_System.git
cd Student_Support_System
2. Create and activate a virtual environment
bash
py -m venv venv
venv\Scripts\activate
3. Install dependencies
bash
py -m pip install -r requirements.txt
4. Set a secret key (recommended)
bash
set SECRET_KEY=your-own-long-random-string
5. Run the application
bash
py app.py

Then open your browser and visit: http://127.0.0.1:5000

SECURITY CONSIDERATIONS
Passwords are stored as hashes, never as plain text.
Session management is handled by Flask-Login.
Secrets such as SECRET_KEY should be set through environment variables and never committed to the repository.
The database file is excluded via .gitignore.
Role-based access control is planned so only authorised staff can view and manage cases.

FUTURE IMPROVEMENTS

Staff dashboard with filtering and search
Email notifications for case updates
Audit logs of staff actions
File attachments for supporting evidence
Deployment to a cloud platform
Automated tests

SCREENSHOTS
NOT: Screenshots will be added as the interface is completed.

Author

Faustina Kelechi Ewulonu MSc Data Science and Artificial Intelligence GitHub: @kctina12

Author

Your Name MSc Data Science and Artificial Intelligence GitHub: @kctina12
